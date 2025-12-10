from django.db import models
from django.core.validators import MinLengthValidator

class Company(models.Model):
    # id is automatically created as primary key by Django
    company_name = models.CharField(
        max_length=255,
        validators=[MinLengthValidator(5)]  # at least 5 characters
    )
    email_id = models.EmailField()  # mandatory & valid email
    company_code = models.CharField(
        max_length=50,
        unique=True,
        blank=True,
        null=True   # not mandatory
    )
    website = models.URLField(
        blank=True,
        null=True   # not mandatory
    )
    created_time = models.DateTimeField(
        auto_now_add=True  # record created time automatically
    )

    def __str__(self):
        return self.company_name

