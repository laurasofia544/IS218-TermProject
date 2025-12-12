from django import forms
from .models import Feedback, Product

class FeedbackForm(forms.ModelForm):
    rating = forms.ChoiceField(choices=[(i, f"{i} Star") for i in range(1, 6)])

    class Meta:
        model = Feedback
        fields = ["rating", "comment"]
        widgets = {
            "comment": forms.Textarea(attrs={"rows": 4, "placeholder": "Write your review..."})
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "description", "price", "image"]
