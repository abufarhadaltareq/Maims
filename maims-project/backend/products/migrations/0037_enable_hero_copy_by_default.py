from django.db import migrations, models


def set_existing_hero_copy(apps, schema_editor, enabled):
    settings_model = apps.get_model('products', 'HeroBannerSettings')
    settings_model.objects.using(schema_editor.connection.alias).filter(
        show_hero_copy=not enabled,
    ).update(show_hero_copy=enabled)


def disable_existing_hero_copy(apps, schema_editor):
    set_existing_hero_copy(apps, schema_editor, False)


def enable_existing_hero_copy(apps, schema_editor):
    set_existing_hero_copy(apps, schema_editor, True)


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0036_video_media_storage'),
    ]

    operations = [
        migrations.AlterField(
            model_name='herobannersettings',
            name='show_hero_copy',
            field=models.BooleanField(
                default=False,
                help_text='Show slide headings, badges, descriptions and call-to-action links over the images.',
                verbose_name='Show hero text',
            ),
        ),
        migrations.RunPython(disable_existing_hero_copy, enable_existing_hero_copy),
    ]
