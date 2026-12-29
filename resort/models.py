from django.db import models


class Enquiry(models.Model):
    name = models.CharField("name", max_length=100)
    phone = models.CharField("your phone number", max_length=20, blank=True)
    check_in = models.DateField("check-in date")
    check_out = models.DateField("check-out date")
    adults = models.PositiveSmallIntegerField("adults", default=2)
    children = models.PositiveSmallIntegerField("children (6 to 12 years)", default=0)
    infants = models.PositiveSmallIntegerField("infants (5 years and below)", default=0)
    # No longer asked on the website. Kept so older enquiries still show their note.
    message = models.TextField("note", max_length=1000, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    answered = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created"]
        verbose_name_plural = "enquiries"

    def __str__(self):
        return f"{self.name}, {self.check_in:%d %b %Y}"

    @property
    def nights(self):
        return (self.check_out - self.check_in).days
