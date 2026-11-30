from unittest.mock import patch

from django.contrib import admin
from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings

from .admin import LeadAdmin
from .models import Lead
from .simulation_format import SIMULATION_SECTIONS, format_simulation_text


@override_settings(
    EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
    DEFAULT_FROM_EMAIL='noema-test@example.com',
    NOEMA_CONTACT_EMAIL='sales-test@example.com',
)
class LeadDeliveryTests(TestCase):
    def setUp(self):
        cache.clear()
        self.contact = {
            'first_name': 'TEST NOEMA', 'last_name': 'DEPLOIEMENT',
            'email': 'deployment-test@example.com',
            'phone_whatsapp': '+225000000001',
            'residence_country': "Côte d'Ivoire",
            'consent_data_processing': True, 'website': '',
        }

    def test_financing_is_saved_with_empty_honeypot_and_reply_to(self):
        simulation = {
            'apartment_id': 'apt-t2-noema',
            'apartment_ref': 'NOEMA-T2-01',
            'apartment_price': 59000000,
            'down_payment': 5899677,
            'loan_amount': 53100323,
            'monthly_payment': 750662,
            'duration_years': 8,
            'interest_rate': 8,
            'loan_to_value_percent': 90,
            'rental_occupied_days': 20,
            'rental_daily_rate_eur': 60,
            'rental_gross_income_eur': 1200,
            'rental_structure_share_eur': 240,
            'rental_owner_income_eur': 960,
            'rental_owner_income': 629718.72,
            'rental_recognition_rate': 1,
            'rental_recognized_income': 629718.72,
            'rental_property_charges': 0,
            'rental_cash_flow': -120943.28,
            'rental_effort': 120943.28,
            'personal_income': 5903613,
            'monthly_income': 6533331.72,
            'existing_loans': 1180723,
            'total_monthly_commitment': 1931385,
            'available_monthly_income': 4601946.72,
            'recommended_monthly_budget': 2286666,
            'debt_ratio_percent': 29.6,
            'debt_ratio_threshold': 35,
            'debt_ratio_gap': 0,
            'minimum_income_required': 5581242.857142857,
            'living_expenses': 0,
            'remaining_income': 4601946.72,
            'is_debt_ratio_healthy': True,
            'new_calculation_detail': 'included as an extra',
        }
        inputs = {
            **self.contact,
            'age': 35,
            'employment_status': 'Cadre / Salarié',
            'professional_seniority_years': 5,
            'project_purpose': 'Je prépare mon retour à Abidjan',
            'funds_availability': 'Disponible immédiatement',
            'monthly_net_income': 5903613,
            'additional_monthly_income': 0,
            'has_co_borrower': False,
            'co_borrower_monthly_income': 0,
            'down_payment': 5899677,
            'existing_monthly_loans': 1180723,
            'desired_duration_years': 8,
        }
        response = self.client.post(
            '/api/leads/',
            {**inputs, 'simulation': simulation},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201, response.content)
        self.assertTrue(Lead.objects.filter(pk=response.json()['data']['id']).exists())
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].reply_to, [self.contact['email']])
        self.assertEqual(mail.outbox[0].to, ['sales-test@example.com'])
        self.assertIn('Paramètres communiqués', mail.outbox[0].body)
        self.assertIn('Situation professionnelle : Cadre / Salarié', mail.outbox[0].body)
        self.assertIn('Objectif du projet : Je prépare mon retour à Abidjan', mail.outbox[0].body)
        self.assertIn('Revenus mensuels nets : 5 903 613 FCFA', mail.outbox[0].body)
        self.assertIn('Co-emprunteur : Non', mail.outbox[0].body)
        self.assertIn('Résultats de la simulation :\nFinancement', mail.outbox[0].body)
        self.assertIn('Montant à financer : 53 100 323 FCFA', mail.outbox[0].body)
        self.assertIn('Taux annuel : 8 %', mail.outbox[0].body)
        self.assertIn('Revenu propriétaire estimé : 629 719 FCFA', mail.outbox[0].body)
        self.assertIn('Taux d’endettement dans le seuil : Oui', mail.outbox[0].body)
        self.assertIn('Apartment id : apt-t2-noema', mail.outbox[0].body)
        self.assertIn('New calculation detail : included as an extra', mail.outbox[0].body)
        self.assertNotIn("'loan_amount':", mail.outbox[0].body)

    def test_simulation_mail_formatter_includes_every_known_and_extra_field(self):
        simulation = {
            key: False if kind == 'boolean' else 1
            for _, fields in SIMULATION_SECTIONS
            for key, _, kind in fields
        }
        simulation.update({'apartment_id': 'apt-test', 'future_result': 42})

        formatted = format_simulation_text(simulation)

        for _, fields in SIMULATION_SECTIONS:
            for key, label, _ in fields:
                with self.subTest(key=key):
                    self.assertIn(f'{label} :', formatted)
        self.assertIn('Apartment id : apt-test', formatted)
        self.assertIn('Future result : 42', formatted)

    def test_spam_honeypot_does_not_create_a_lead(self):
        response = self.client.post('/api/leads/', {**self.contact, 'website': 'spam'}, content_type='application/json')
        self.assertEqual(response.status_code, 400)
        self.assertFalse(Lead.objects.filter(email=self.contact['email']).exists())

    def appointment(self):
        return {
            **self.contact, 'appointment_date': '2030-01-15',
            'appointment_time': '10:00', 'appointment_mode': 'visio',
            'timezone': 'Africa/Abidjan',
        }

    def test_appointment_is_persistent_and_mail_has_reply_to(self):
        response = self.client.post('/api/leads/appointment-notification/', self.appointment(), content_type='application/json')
        self.assertEqual(response.status_code, 201, response.content)
        lead = Lead.objects.get(pk=response.json()['data']['lead_id'])
        self.assertEqual(lead.pipeline_stage, 'meeting_scheduled')
        self.assertIn('2030-01-15', lead.notes)
        self.assertEqual(mail.outbox[0].reply_to, [self.contact['email']])

    @patch('apps.leads.serializers.EmailMessage.send', side_effect=OSError('SMTP unavailable'))
    def test_appointment_is_saved_but_failure_is_not_reported_as_mail_success(self, _send):
        response = self.client.post('/api/leads/appointment-notification/', self.appointment(), content_type='application/json')
        self.assertEqual(response.status_code, 502)
        self.assertEqual(Lead.objects.filter(email=self.contact['email']).count(), 1)

    @patch('apps.leads.serializers.EmailMessage.send', side_effect=OSError('SMTP unavailable'))
    def test_financing_lead_survives_mail_outage(self, _send):
        response = self.client.post('/api/leads/', self.contact, content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Lead.objects.filter(pk=response.json()['data']['id']).exists())


class LeadAdminSimulationSummaryTests(TestCase):
    def setUp(self):
        self.lead_admin = LeadAdmin(Lead, admin.site)

    def test_simulation_is_presented_with_labels_and_formatted_values(self):
        lead = Lead(
            first_name="Test",
            last_name="Prospect",
            phone_whatsapp="+225000000001",
            email="simulation-test@example.com",
            residence_country="Côte d'Ivoire",
            simulation_data={
                "loan_amount": 53100323,
                "interest_rate": 8,
                "rental_owner_income": 629718.72,
                "is_debt_ratio_healthy": True,
            },
        )

        summary = str(self.lead_admin.simulation_summary(lead))

        self.assertIn("Financement", summary)
        self.assertIn("Montant à financer", summary)
        self.assertIn("53 100 323 FCFA", summary)
        self.assertIn("Taux annuel", summary)
        self.assertIn("8 %", summary)
        self.assertIn("Revenus locatifs", summary)
        self.assertIn("629 719 FCFA", summary)
        self.assertIn("Oui", summary)
        self.assertNotIn("loan_amount", summary)

    def test_empty_or_invalid_simulation_displays_a_clear_message(self):
        for simulation_data in ({}, [], None):
            with self.subTest(simulation_data=simulation_data):
                lead = Lead(simulation_data=simulation_data)
                self.assertEqual(
                    self.lead_admin.simulation_summary(lead),
                    "Aucune donnée de simulation enregistrée.",
                )
