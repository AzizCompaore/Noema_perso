from django import forms
from django.contrib import admin
from django.db import transaction
from django.utils.html import format_html, format_html_join

from .models import ConstructionMilestone, ConstructionShowcase


def set_current_stage(milestone, previous_active_stages=None):
    if previous_active_stages is None:
        previous_active_stages = list(
            ConstructionMilestone.objects.filter(status="in_progress")
            .exclude(pk=milestone.pk)
            .values_list("pk", "stage_number")
        )

    previous_ids = [pk for pk, _stage_number in previous_active_stages]
    completed_ids = [
        pk for pk, stage_number in previous_active_stages
        if stage_number < milestone.stage_number
    ]
    active_stages = ConstructionMilestone.objects.filter(pk__in=previous_ids)
    active_stages.filter(pk__in=completed_ids).update(
        status="completed",
        progress_percent=100,
    )
    active_stages.exclude(pk__in=completed_ids).update(status="upcoming")


class ConstructionMilestoneAdminForm(forms.ModelForm):
    progress_percent = forms.IntegerField(
        label="Avancement (%)",
        min_value=0,
        max_value=100,
        help_text="Saisissez un pourcentage entre 0 et 100.",
    )

    class Meta:
        model = ConstructionMilestone
        fields = ("title", "status", "progress_percent", "photo")


class ConstructionMilestoneChangeListFormSet(forms.BaseModelFormSet):
    def save(self, commit=True):
        newly_active_form = next(
            (
                form for form in self.forms
                if "status" in form.changed_data
                and form.cleaned_data.get("status") == "in_progress"
            ),
            None,
        )
        previous_active_stages = []
        if commit and newly_active_form:
            previous_active_stages = list(
                self.model.objects.filter(status="in_progress")
                .exclude(pk=newly_active_form.instance.pk)
                .values_list("pk", "stage_number")
            )

        saved_instances = super().save(commit=commit)
        if commit and newly_active_form:
            set_current_stage(newly_active_form.instance, previous_active_stages)
        return saved_instances


@admin.register(ConstructionMilestone)
class ConstructionMilestoneAdmin(admin.ModelAdmin):
    form = ConstructionMilestoneAdminForm
    list_display = ("stage_number", "title", "status", "progress_percent", "photo_preview")
    list_editable = ("title", "status", "progress_percent")
    list_filter = ("status",)
    ordering = ("stage_number",)
    fields = ("stage_number", "title", "status", "progress_percent", "photo")
    readonly_fields = ("stage_number",)

    def get_changelist_form(self, request, **kwargs):
        kwargs.setdefault("form", self.form)
        return super().get_changelist_form(request, **kwargs)

    def get_changelist_formset(self, request, **kwargs):
        kwargs.setdefault("formset", ConstructionMilestoneChangeListFormSet)
        return super().get_changelist_formset(request, **kwargs)

    def save_model(self, request, obj, form, change):
        if obj.status == "in_progress":
            set_current_stage(obj)
        super().save_model(request, obj, form, change)

    @admin.display(description="Photo")
    def photo_preview(self, obj):
        if not obj.photo:
            return "Aucune photo"
        return format_html(
            '<img src="{}" alt="Photo de l’étape {}" style="max-width:120px;max-height:72px;object-fit:cover;border-radius:4px;">',
            obj.photo.url,
            obj.stage_number,
        )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ConstructionShowcase)
class ConstructionShowcaseAdmin(admin.ModelAdmin):
    fields = ("title", "caption", "photo", "photo_2", "photo_3", "photo_preview")
    readonly_fields = ("photo_preview",)
    photo_fields = ("photo", "photo_2", "photo_3")

    def save_model(self, request, obj, form, change):
        previous_photos = {}
        if change:
            previous = self.model.objects.get(pk=obj.pk)
            previous_photos = {
                getattr(previous, field_name).name: self.model._meta.get_field(field_name).storage
                for field_name in self.photo_fields
                if getattr(previous, field_name)
            }

        super().save_model(request, obj, form, change)

        current_photo_names = {
            getattr(obj, field_name).name
            for field_name in self.photo_fields
            if getattr(obj, field_name)
        }
        replaced_names = set(previous_photos) - current_photo_names
        if not replaced_names:
            return

        shared_photo_names = set()
        other_showcases = self.model.objects.exclude(pk=obj.pk).values_list(*self.photo_fields)
        for photo_names in other_showcases:
            shared_photo_names.update(name for name in photo_names if name)

        for photo_name in replaced_names - shared_photo_names:
            storage = previous_photos[photo_name]
            transaction.on_commit(
                lambda name=photo_name, photo_storage=storage: photo_storage.delete(name)
            )

    @admin.display(description="Aperçu de la photo")
    def photo_preview(self, obj):
        photos = [photo for photo in (obj.photo, obj.photo_2, obj.photo_3) if photo]
        if not photos:
            return "La photo par défaut du site sera affichée."
        return format_html(
            '<div style="display:flex;gap:8px;flex-wrap:wrap;">{}</div>',
            format_html_join(
                "",
                '<img src="{}" alt="Photo de chantier" style="max-width:240px;max-height:160px;object-fit:cover;border-radius:8px;">',
                ((photo.url,) for photo in photos),
            ),
        )

    def has_add_permission(self, request):
        return not ConstructionShowcase.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
