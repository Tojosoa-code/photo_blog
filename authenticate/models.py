from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser) :
	CREATOR = 'CREATOR'
	SUBSCRIBER = 'SUBSCRIBER'

	ROLES_CHOICES = (
		(CREATOR, 'Créateur'),
		(SUBSCRIBER, 'Abonné'),
	)

	profile_photo = models.ImageField(verbose_name='Photo de profil')
	role = models.CharField(max_length=10, choices=ROLES_CHOICES, verbose_name='Rôle')
