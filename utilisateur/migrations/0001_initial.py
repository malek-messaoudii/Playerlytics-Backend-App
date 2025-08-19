
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='utilisateur',
            fields=[
                ('id', models.AutoField(primary_key=True, serialize=False)),
                ('password', models.CharField(max_length=255)),
                ('confirmpassword', models.CharField(max_length=255)),
                ('is_active', models.BooleanField(default=True)),
                ('role', models.CharField(max_length=255)),
            ],
            options={
                'db_table': 'Utilisateur',
            },
        ),
        migrations.CreateModel(
            name='organisation',
            fields=[
                ('utilisateur_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='utilisateur.utilisateur')),
                ('nomclub', models.CharField(max_length=255)),
                ('emailclub', models.EmailField(max_length=254, unique=True)),
                ('localisation', models.CharField(max_length=255)),
                ('nomresponsable', models.CharField(max_length=255)),
                ('telephone', models.CharField(max_length=20, unique=True)),
                ('idfederal', models.CharField(max_length=255)),
            ],
            options={
                'db_table': 'Organisation',
            },
            bases=('utilisateur.utilisateur',),
        ),
    ]
