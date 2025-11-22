from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class AnonBurstRateThrottle(AnonRateThrottle):
    scope = 'anon_burst'
    rate = '100/hour'


class UserBurstRateThrottle(UserRateThrottle):
    scope = 'user_burst'
    rate = '1000/hour'


class AnonSustainedRateThrottle(AnonRateThrottle):
    scope = 'anon_sustained'
    rate = '1000/day'


class UserSustainedRateThrottle(UserRateThrottle):
    scope = 'user_sustained'
    rate = '10000/day'
