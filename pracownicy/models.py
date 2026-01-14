from django.db import models

class Pracownik(models.Model):
    imie = models.CharField(max_length=100)
    stanowisko = models.CharField(max_length=100)
    brutto = models.DecimalField(max_digits=10, decimal_places=2)
    netto = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def save(self, *args, **kwargs):
        self.netto = float(self.brutto) * 0.88
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.imie} ({self.stanowisko})"

    # --- NOWOŚĆ: Tłumaczenie nazw w panelu ---
    class Meta:
        verbose_name = "Pracownik"
        verbose_name_plural = "Pracownicy"