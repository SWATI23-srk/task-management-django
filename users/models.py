from django.db import models
import uuid
# Create your models here.
from django.conf import settings
from django.contrib.auth.models import Group


class Group(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, unique=True, help_text='Name of the group')
    admin = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="managed_groups",
        help_text="The user who is the admin of this group."
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Group"
        verbose_name_plural = "Groups"
        ordering = ['name']

    def _str_(self):
        return self.name 

    
class Membership(models.Model):
    user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    related_name= 'membership',
    help_text="The user participating in the group"
    )

    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name="members",
        help_text="The group user is the member of "
    )

    date_joined = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Membership"
        verbose_name_plural="Memberships"
        ordering=['user__username']

    def __str__(self):
        return f"{self.user.username} in {self.group.name}"


