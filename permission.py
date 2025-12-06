from rest_framework.permissions import BasePermission
from .models import Policy
from .utils import safe_eval

class HybridPermission(BasePermission):
    """
    Check policies in DB. Policy matches if:
      - enabled
      - requested action in policy.actions
      - if policy.role: user must be in that group
      - if condition provided: evaluate with context (user, obj, request)
    First matching policy that allows wins; otherwise deny.
    """

    def has_permission(self, request, view):
        # check view-level (no object) policies e.g., create/list
        action = self._action_from_request(request, view)
        user = request.user if request.user.is_authenticated else None
        policies = Policy.objects.filter(enabled=True).order_by('priority')
        for p in policies:
            if action not in [a.strip() for a in p.actions.split(',')]:
                continue
            # RBAC role check
            if p.role and (not user or p.role not in user.groups.all()):
                continue
            # ABAC condition check (if any)
            if p.condition:
                try:
                    ctx = {'user': user, 'obj': None, 'request': request}
                    allowed = bool(safe_eval(p.condition, ctx))
                except Exception:
                    allowed = False
                if allowed:
                    return True
                else:
                    continue
            # If role matched and no condition -> allow
            return True
        return False

    def has_object_permission(self, request, view, obj):
        action = self._action_from_request(request, view)
        user = request.user if request.user.is_authenticated else None
        policies = Policy.objects.filter(enabled=True).order_by('priority')
        for p in policies:
            if action not in [a.strip() for a in p.actions.split(',')]:
                continue
            if p.role and (not user or p.role not in user.groups.all()):
                continue
            if p.condition:
                try:
                    ctx = {'user': user, 'obj': obj, 'request': request}
                    allowed = bool(safe_eval(p.condition, ctx))
                except Exception:
                    allowed = False
                if allowed:
                    return True
                else:
                    continue
            return True
        return False

    def _action_from_request(self, request, view):
        # simple map: GET->read, POST->create, PUT/PATCH->update, DELETE->delete
        if request.method == 'GET':
            return 'read'
        if request.method == 'POST':
            return 'create'
        if request.method in ('PUT', 'PATCH'):
            return 'update'
        if request.method == 'DELETE':
            return 'delete'
        return 'read'
