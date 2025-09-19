
from django.contrib import admin
from .models import Profile, Abonnement, Blocage, Hashtag, Ville, Message

admin.site.register(Profile)
admin.site.register(Abonnement)
admin.site.register(Blocage)
admin.site.register(Hashtag)
admin.site.register(Ville)
admin.site.register(Message)
