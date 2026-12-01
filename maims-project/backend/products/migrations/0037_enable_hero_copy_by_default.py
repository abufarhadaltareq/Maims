from django.db import migrations, models


def enable_existing_hero_copy(apps, schema_editor):
    settings_model = apps.get_model('products', 'HeroBannerSettings')
    settings_model.objects.using(schema_editor.connection.alias).filter(
        show_hero_copy=False,
    ).update(show_hero_copy=True)


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0036_video_media_storage'),
    ]

    operations = [
        migrations.AlterField(
            model_name='herobannersettings',
            name='show_hero_copy',
            field=models.BooleanField(
                default=True,
                help_text='Show slide headings, badges, descriptions and call-to-action links over the images.',
                verbose_name='Show hero text',
            ),
        ),
        migrations.RunPython(enable_existing_hero_copy, migrations.RunPython.noop),
    ]
