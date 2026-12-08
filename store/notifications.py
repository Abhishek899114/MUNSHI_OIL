from django.conf import settings
from django.core.mail import send_mail

def notify_new_order(order):
    subject = f"New Munshi Oil order #{order.pk}"
    body = (
        f"New order received.\\n\\n"
        f"Customer: {order.customer_name}\\n"
        f"Phone: {order.phone}\\n"
        f"Product: {order.product.name} ({order.product.size_label})\\n"
        f"Quantity: {order.quantity}\\n"
        f"Delivery address: {order.delivery_address}\\n"
        f"Admin: /admin/store/order/{order.pk}/change/"
    )
    recipients = [settings.BUSINESS_EMAIL]
    send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, recipients, fail_silently=True)

    if order.email:
        send_mail(
            f"Munshi Oil order received - #{order.pk}",
            f"Thank you {order.customer_name}. We have received your order request. Our team will contact you to confirm it.",
            settings.DEFAULT_FROM_EMAIL,
            [order.email],
            fail_silently=True,
        )

def notify_new_enquiry(enquiry):
    body = f"Name: {enquiry.name}\\nContact: {enquiry.contact}\\nMessage: {enquiry.message}"
    send_mail(
        "New enquiry from Munshi Oil website",
        body,
        settings.DEFAULT_FROM_EMAIL,
        [settings.BUSINESS_EMAIL],
        fail_silently=True,
    )
