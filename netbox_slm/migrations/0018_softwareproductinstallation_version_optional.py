import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("netbox_slm", "0017_shorten_email_permission_codenames"),
    ]

    operations = [
        migrations.AlterField(
            model_name="softwareproductinstallation",
            name="version",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.PROTECT,
                to="netbox_slm.softwareproductversion",
                verbose_name="version",
            ),
        ),
    ]
