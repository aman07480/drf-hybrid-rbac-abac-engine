from django.db import models
from django.contrib.auth.models import Group, User

class Policy(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    # allowed actions: e.g., 'read,create,update,delete'
    actions = models.CharField(max_length=200, default='read')
    # role required (optional): tie to Django Group (RBAC)
    role = models.ForeignKey(Group, null=True, blank=True, on_delete=models.SET_NULL)
    # ABAC rule expression (simple DSL) evaluated at runtime
    # Example: "user.is_staff and obj.owner_id == user.id" or "user.department == 'sales' and request.method == 'GET'"
    condition = models.TextField(blank=True, help_text="Python expression with `user`, `obj`, `request` in context")
    enabled = models.BooleanField(default=True)
    priority = models.IntegerField(default=100)  # lower = higher priority

    class Meta:
        ordering = ['priority', 'name']

    def __str__(self):
        return self.name
