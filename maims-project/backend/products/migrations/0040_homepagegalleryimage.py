from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0039_alter_sitesettings_notification_email'),
    ]

    operations = [
        migrations.CreateModel(
            name='HomepageGalleryImage',
            fields=[
                ('id', models.BigAutoField(
                    auto_created=True,
                    primary_key=True,
                    serialize=False,
                    verbose_name='ID',
                )),
                ('image', models.ImageField(upload_to='uploads/home-gallery/')),
                ('order', models.PositiveIntegerField(default=0)),
                ('is_active', models.BooleanField(default=True)),
            ],
            options={
                'ordering': ('order', 'id'),
                'verbose_name': 'homepage gallery image',
                'verbose_name_plural': 'homepage gallery images',
            },
        ),
    ]
