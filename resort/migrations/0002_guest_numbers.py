from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("resort", "0001_initial")]

    operations = [
        migrations.RenameField("enquiry", "guests", "adults"),
        migrations.AlterField("enquiry", "adults", models.PositiveSmallIntegerField("adults", default=2)),
        migrations.AddField("enquiry", "children",
                            models.PositiveSmallIntegerField("children (6 to 12 years)", default=0)),
        migrations.AddField("enquiry", "infants",
                            models.PositiveSmallIntegerField("infants (below 5 years)", default=0)),
        migrations.AlterField("enquiry", "name", models.CharField("name", max_length=100)),
        migrations.AlterField("enquiry", "phone",
                              models.CharField("your phone number", max_length=20, blank=True)),
        migrations.AlterField("enquiry", "check_in", models.DateField("check-in date")),
        migrations.AlterField("enquiry", "check_out", models.DateField("check-out date")),
        migrations.AlterField("enquiry", "message", models.TextField("note", max_length=1000, blank=True)),
    ]
