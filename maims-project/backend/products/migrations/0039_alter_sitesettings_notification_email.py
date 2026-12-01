from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0038_merge_0037_branches'),
    ]

    operations = [
        migrations.AlterField(
            model_name='sitesettings',
            name='notification_email',
            field=models.EmailField(
                blank=True,
                help_text=(
                    'Address that receives order alerts and storefront contact '
                    'messages. Set this to enable the storefront footer contact form.'
                ),
                max_length=254,
                null=True,
            ),
        ),
    ]
