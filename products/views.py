from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from .models import Product, Feedback
from .forms import FeedbackForm, ProductForm

def product_list(request):
    products = Product.objects.all().order_by("id")
    return render(request, "products/product_list.html", {"products": products})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    feedback_list = product.feedback.all().order_by("-created_at")

    form = FeedbackForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        fb = form.save(commit=False)
        fb.product = product
        fb.rating = int(form.cleaned_data["rating"])
        fb.save()
        return redirect("product_detail", product_id=product.id)

    return render(
        request,
        "products/product_detail.html",
        {"product": product, "form": form, "feedback_list": feedback_list},
    )


def is_staff(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(is_staff)
def feedback_report(request):
    all_feedback = Feedback.objects.select_related("product").order_by("-created_at")
    return render(request, "reports/feedback_report.html", {"all_feedback": all_feedback})


@user_passes_test(is_staff)
def product_create(request):
    form = ProductForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("product_list")
    return render(request, "products/product_form.html", {"form": form, "mode": "Create"})


@user_passes_test(is_staff)
def product_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    form = ProductForm(request.POST or None, instance=product)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("product_detail", product_id=product.id)
    return render(request, "products/product_form.html", {"form": form, "mode": "Edit"})


@user_passes_test(is_staff)
def product_delete(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    return render(request, "products/product_form.html", {"product": product, "mode": "Delete"})
