from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("resort", "0002_guest_numbers")]

    operations = [
        migrations.AlterField("enquiry", "infants",
                              models.PositiveSmallIntegerField("infants (5 years and below)", default=0)),
    ]
