from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Enquiry


def details(**changes):
    today = timezone.localdate()
    return {"name": "Test Guest", "phone": "+91 90000 00000", "check_in": today + timedelta(days=3),
            "check_out": today + timedelta(days=5), "adults": 2, "children": 1, "infants": 0, **changes}


class LandingPageTests(TestCase):
    def test_resort_number_is_shown_once(self):
        self.assertContains(self.client.get("/"), "79071 09996", count=1)

    def test_enquiry_is_saved(self):
        self.assertContains(self.client.post("/", details(), follow=True), "Enquiry sent")
        saved = Enquiry.objects.get()
        self.assertEqual((saved.adults, saved.children, saved.infants, saved.nights), (2, 1, 0, 2))

    def test_bad_enquiries_are_not_saved(self):
        today = timezone.localdate()
        for bad in ({"phone": "abc"}, {"phone": ""}, {"adults": 0}, {"children": -1}, {"infants": 51},
                    {"check_in": today - timedelta(days=1)}, {"check_out": today + timedelta(days=3)}, {"name": ""}):
            with self.subTest(bad):
                self.assertEqual(self.client.post("/", details(**bad)).status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)

    def test_spam_is_dropped(self):
        self.client.post("/", details(website="http://spam"))
        self.assertEqual(Enquiry.objects.count(), 0)


class DashboardTests(TestCase):
    def setUp(self):
        users = get_user_model().objects
        users.create_user("owner", password="hill-view-180", is_staff=True)
        users.create_user("visitor", password="hill-view-180")
        self.enquiry = Enquiry.objects.create(**details())

    def login(self, name):
        return self.client.post(reverse("login"), {"username": name, "password": "hill-view-180"})

    def test_needs_login(self):
        self.assertRedirects(self.client.get("/dashboard/"), "/login/?next=/dashboard/")
        self.client.post(reverse("set_answered", args=[self.enquiry.pk]), {"answered": "1"})
        self.enquiry.refresh_from_db()
        self.assertFalse(self.enquiry.answered)

    def test_only_staff_can_log_in(self):
        self.assertEqual(self.login("visitor").status_code, 200)
        self.assertRedirects(self.login("owner"), "/dashboard/")

    def test_view_search_and_answer(self):
        self.login("owner")
        self.assertContains(self.client.get("/dashboard/"), "Test Guest")
        self.assertNotContains(self.client.get("/dashboard/?q=nobody"), "Test Guest")
        self.client.post(reverse("set_answered", args=[self.enquiry.pk]), {"answered": "1", "show": "new"})
        self.client.get("/dashboard/")  # clears the confirmation message
        self.assertNotContains(self.client.get("/dashboard/"), "Test Guest")
        self.assertContains(self.client.get("/dashboard/?show=answered"), "Test Guest")

    def test_log_out(self):
        self.login("owner")
        self.assertRedirects(self.client.post("/logout/"), "/login/")
        self.assertEqual(self.client.get("/dashboard/").status_code, 302)
