import json
from decimal import Decimal


SIMULATION_SECTIONS = (
    ("Financement", (
        ("apartment_price", "Prix du logement", "fcfa"),
        ("down_payment", "Apport personnel", "fcfa"),
        ("loan_amount", "Montant à financer", "fcfa"),
        ("monthly_payment", "Mensualité estimée", "fcfa"),
        ("duration_years", "Durée du prêt", "years"),
        ("interest_rate", "Taux annuel", "percent"),
        ("loan_to_value_percent", "Part financée par le prêt", "percent"),
    )),
    ("Revenus locatifs", (
        ("rental_occupied_days", "Jours de location estimés par mois", "days"),
        ("rental_daily_rate_eur", "Tarif journalier", "eur"),
        ("rental_gross_income_eur", "Revenu locatif brut", "eur"),
        ("rental_structure_share_eur", "Part de gestion", "eur"),
        ("rental_owner_income_eur", "Revenu propriétaire estimé", "eur"),
        ("rental_owner_income", "Revenu propriétaire estimé", "fcfa"),
        ("rental_recognition_rate", "Part des revenus locatifs retenue", "ratio"),
        ("rental_recognized_income", "Revenu locatif retenu", "fcfa"),
        ("rental_property_charges", "Charges du logement", "fcfa"),
        ("rental_cash_flow", "Cash-flow locatif estimé", "fcfa"),
        ("rental_effort", "Effort mensuel après loyers", "fcfa"),
    )),
    ("Revenus et solvabilité", (
        ("personal_income", "Revenus personnels mensuels", "fcfa"),
        ("monthly_income", "Revenus mensuels retenus", "fcfa"),
        ("existing_loans", "Crédits mensuels existants", "fcfa"),
        ("total_monthly_commitment", "Engagements mensuels totaux", "fcfa"),
        ("available_monthly_income", "Revenu disponible estimé", "fcfa"),
        ("recommended_monthly_budget", "Budget mensuel recommandé", "fcfa"),
        ("debt_ratio_percent", "Taux d’endettement estimé", "percent"),
        ("debt_ratio_threshold", "Seuil d’endettement", "percent"),
        ("debt_ratio_gap", "Dépassement du seuil", "percent"),
        ("minimum_income_required", "Revenu minimum requis", "fcfa"),
        ("living_expenses", "Dépenses de vie estimées", "fcfa"),
        ("remaining_income", "Reste à vivre estimé", "fcfa"),
        ("is_debt_ratio_healthy", "Taux d’endettement dans le seuil", "boolean"),
    )),
)


def format_simulation_value(value, kind=""):
    if kind == "boolean" or isinstance(value, bool):
        return "Oui" if value else "Non"
    if isinstance(value, (int, float, Decimal)):
        if kind == "fcfa":
            return f"{value:,.0f}".replace(",", " ") + " FCFA"
        if kind == "eur":
            return f"{value:,.2f}".replace(",", " ").replace(".", ",") + " €"
        if kind == "percent":
            return f"{value:g} %"
        if kind == "ratio":
            return f"{value * 100:g} %"
        if kind == "years":
            return f"{value:g} an(s)"
        if kind == "days":
            return f"{value:g} jours"
        return f"{value:g}"
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, indent=2)
    return str(value)


def format_simulation_text(data):
    if not isinstance(data, dict) or not data:
        return "Aucune donnée de simulation enregistrée."

    sections = []
    known_keys = set()
    for title, fields in SIMULATION_SECTIONS:
        rows = []
        for key, label, kind in fields:
            if key in data:
                known_keys.add(key)
                rows.append(f"  {label} : {format_simulation_value(data[key], kind)}")
        if rows:
            sections.append(f"{title}\n" + "\n".join(rows))

    extra_rows = [
        f"  {key.replace('_', ' ').capitalize()} : {format_simulation_value(value)}"
        for key, value in data.items()
        if key not in known_keys
    ]
    if extra_rows:
        sections.append("Autres données\n" + "\n".join(extra_rows))

    return "\n\n".join(sections)


def format_simulation_inputs(lead):
    def value_or_unspecified(value, kind=""):
        return "Non précisé" if value is None or value == "" else format_simulation_value(value, kind)

    rows = (
        ("Âge", f"{lead.age} ans" if lead.age is not None else "Non précisé"),
        ("Situation professionnelle", value_or_unspecified(lead.employment_status)),
        ("Ancienneté professionnelle", value_or_unspecified(lead.professional_seniority_years, "years")),
        ("Objectif du projet", value_or_unspecified(lead.project_purpose)),
        ("Disponibilité des fonds", value_or_unspecified(lead.funds_availability)),
        ("Revenus mensuels nets", value_or_unspecified(lead.monthly_net_income, "fcfa")),
        ("Revenus complémentaires mensuels", value_or_unspecified(lead.additional_monthly_income, "fcfa")),
        ("Co-emprunteur", format_simulation_value(lead.has_co_borrower, "boolean")),
        ("Revenus mensuels du co-emprunteur", value_or_unspecified(lead.co_borrower_monthly_income, "fcfa")),
        ("Apport personnel", value_or_unspecified(lead.down_payment, "fcfa")),
        ("Crédits et charges mensuels existants", value_or_unspecified(lead.existing_monthly_loans, "fcfa")),
        ("Durée souhaitée", value_or_unspecified(lead.desired_duration_years, "years")),
    )
    return "Paramètres communiqués\n" + "\n".join(
        f"  {label} : {value}" for label, value in rows
    )
