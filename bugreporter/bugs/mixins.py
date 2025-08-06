from django.contrib.auth.mixins import UserPassesTestMixin

class TesterRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.groups.filter(name='Tester').exists()
