
from django.conf import settings
from django.db import models

class Profile(models.Model):
	user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	description = models.TextField(blank=True)
	is_public = models.BooleanField(default=True)

class Abonnement(models.Model):
	follower = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='following', on_delete=models.CASCADE)
	followed = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='followers', on_delete=models.CASCADE)
	created_at = models.DateTimeField(auto_now_add=True)

class Blocage(models.Model):
	blocker = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='blocker', on_delete=models.CASCADE)
	blocked = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='blocked', on_delete=models.CASCADE)
	created_at = models.DateTimeField(auto_now_add=True)

class Hashtag(models.Model):
	name = models.CharField(max_length=100, unique=True)

class Ville(models.Model):
	name = models.CharField(max_length=100, unique=True)

class Message(models.Model):
	author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	content = models.CharField(max_length=280)
	created_at = models.DateTimeField(auto_now_add=True)
	hashtags = models.ManyToManyField(Hashtag, blank=True)
	ville = models.ForeignKey(Ville, null=True, blank=True, on_delete=models.SET_NULL)
	reply_to = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)
	is_retweet = models.BooleanField(default=False)
	retweet_from = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, related_name='retweets', on_delete=models.SET_NULL)
