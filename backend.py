from .models import Policy
from .utils import safe_eval

def is_allowed(user, action, obj=None, request=None):
    qs = Policy.objects.filter(enabled=True).order_by('priority')
    for p in qs:
        if action not in [a.strip() for a in p.actions.split(',')]:
            continue
        if p.role and (not user or p.role not in user.groups.all()):
            continue
        if p.condition:
            try:
                ctx = {'user': user, 'obj': obj, 'request': request}
                if safe_eval(p.condition, ctx):
                    return True
            except Exception:
                continue
        else:
            return True
    return False
