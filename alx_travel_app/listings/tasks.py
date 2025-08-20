from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import Payment

@shared_task
def send_payment_confirmation_email(payment_id):
    try:
        payment = Payment.objects.get(pk=payment_id)
        booking = payment.booking
        user = booking.user

        subject = "Payment Confirmation"
        message = (
            f"Hello {user.username}, \n\n"
            f"Your payment of {payment.amount} for booking {booking.booking_id} "
            f"has been confirmed successfully. \n\n"
            "Thank you for using our service!"
        )
        recipient_list = [user.email]

        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, recipient_list)

    except Payment.DoesNotExist:
        pass
