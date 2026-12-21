from django.conf import settings
from django.db import models


class InsuredPerson(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="insured_profile",
        verbose_name="Uživatelský účet",
    )
    first_name = models.CharField(max_length=100, verbose_name="Jméno")
    last_name = models.CharField(max_length=100, verbose_name="Příjmení")
    email = models.EmailField(unique=True, verbose_name="E-mail")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    street = models.CharField(max_length=150, verbose_name="Ulice a č.p.")
    city = models.CharField(max_length=100, verbose_name="Město")
    zip_code = models.CharField(max_length=10, verbose_name="PSČ")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Vytvořeno")

    class Meta:
        verbose_name = "Pojištěnec"
        verbose_name_plural = "Pojištěnci"
        ordering = ["last_name", "first_name"]
        indexes = [
            models.Index(fields=["last_name", "first_name"]),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Insurance(models.Model):
    class InsuranceType(models.TextChoices):
        PROPERTY = "PROPERTY", "Pojištění majetku"
        TRAVEL = "TRAVEL", "Cestovní pojištění"
        LIFE = "LIFE", "Životní pojištění"
        CAR = "CAR", "Povinné ručení / Havarijní"

    insured_person = models.ForeignKey(
        InsuredPerson,
        on_delete=models.CASCADE,
        related_name="insurances",
        verbose_name="Pojištěnec",
    )
    insurance_type = models.CharField(
        max_length=20,
        choices=InsuranceType.choices,
        verbose_name="Typ pojištění",
    )
    subject = models.CharField(max_length=150, verbose_name="Předmět pojištění")
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name="Pojistná částka (Kč)",
    )
    valid_from = models.DateField(verbose_name="Platnost od")
    valid_to = models.DateField(verbose_name="Platnost do")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Vytvořeno")

    class Meta:
        verbose_name = "Pojištění"
        verbose_name_plural = "Pojištění"
        ordering = ["-valid_from"]

    def __str__(self):
        return f"{self.get_insurance_type_display()} – {self.insured_person}"


class Claim(models.Model):
    class ClaimStatus(models.TextChoices):
        NEW = "NEW", "Nová"
        IN_REVIEW = "IN_REVIEW", "V řešení"
        APPROVED = "APPROVED", "Schváleno k výplatě"
        REJECTED = "REJECTED", "Zamítnuto"

    insurance = models.ForeignKey(
        Insurance,
        on_delete=models.CASCADE,
        related_name="claims",
        verbose_name="Pojištění",
    )
    incident_date = models.DateField(verbose_name="Datum události")
    description = models.TextField(verbose_name="Popis škody")
    claimed_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name="Požadovaná částka (Kč)",
    )
    status = models.CharField(
        max_length=20,
        choices=ClaimStatus.choices,
        default=ClaimStatus.NEW,
        verbose_name="Stav události",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Nahlášeno")

    class Meta:
        verbose_name = "Pojistná událost"
        verbose_name_plural = "Pojistné události"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Událost #{self.id} ({self.get_status_display()})"



