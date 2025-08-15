from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags


@shared_task
def send_welcome_email(user_id, user_email, username):
    """
    Celery task to send a welcome email to newly registered users.
    
    Args:
        user_id (int): The ID of the newly registered user
        user_email (str): The email address of the user
        username (str): The username of the user
    """
    try:
        # Email subject
        subject = 'Welcome to Music App!'
        
        # HTML email content
        html_message = render_to_string('emails/welcome_email.html', {
            'username': username,
            'user_id': user_id,
        })
        
        # Plain text version (fallback)
        plain_message = strip_tags(html_message)
        
        # Send the email
        send_mail(
            subject=subject,
            message=plain_message,
            html_message=html_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user_email],
            fail_silently=False,
        )
        
        return f"Welcome email sent successfully to {user_email}"
        
    except Exception as e:
        # Log the error and re-raise for Celery to handle
        print(f"Failed to send welcome email to {user_email}: {str(e)}")
        raise


@shared_task
def send_password_reset_email(user_email, username, reset_link):
    """
    Celery task to send password reset email.
    
    Args:
        user_email (str): The email address of the user
        username (str): The username of the user
        reset_link (str): The password reset link
    """
    try:
        subject = 'Password Reset - Music App'
        
        html_message = render_to_string('emails/password_reset_email.html', {
            'username': username,
            'reset_link': reset_link,
        })
        
        plain_message = strip_tags(html_message)
        
        send_mail(
            subject=subject,
            message=plain_message,
            html_message=html_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user_email],
            fail_silently=False,
        )
        
        return f"Password reset email sent successfully to {user_email}"
        
    except Exception as e:
        print(f"Failed to send password reset email to {user_email}: {str(e)}")
        raise
