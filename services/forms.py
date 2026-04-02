# traiteurs/forms.py
from django import forms
from .models import Traiteur

class TraiteurForm(forms.ModelForm):
    class Meta:
        model = Traiteur
        fields = [
            'nomcomplet',
            'specialites',
            'description',
            'adresse',
            'est_actif',
            'email',
            'telephone',
            'image',
        ]
        widgets = {
            'specialites': forms.TextInput(attrs={'placeholder': 'Ex: Française, Japonaise'}),
            'description': forms.Textarea(attrs={'rows':4, 'placeholder': 'Description du traiteur'}),
            'adresse': forms.TextInput(attrs={'placeholder': 'Adresse complète'}),
            'telephone': forms.TextInput(attrs={'placeholder': 'Ex: +221 77 123 45 67'}),
        }