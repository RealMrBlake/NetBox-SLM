import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("dcim", "0001_initial"),
        ("virtualization", "0001_initial"),
        ("netbox_slm", "0017_shorten_email_permission_codenames"),
    ]

    operations = [
        migrations.AddField(
            model_name="softwarelicense",
            name="installed_device",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="installed_software_licenses",
                to="dcim.device",
                verbose_name="installed on (device)",
            ),
        ),
        migrations.AddField(
            model_name="softwarelicense",
            name="installed_virtualmachine",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="installed_software_licenses",
                to="virtualization.virtualmachine",
                verbose_name="installed on (virtual machine)",
            ),
        ),
    ]
