from rest_framework.throttling import SimpleRateThrottle




class UserAccountSignUpThrottle(SimpleRateThrottle):
    scope = "signup"

    def get_cache_key(self, request, view):
        return self.get_ident(request)