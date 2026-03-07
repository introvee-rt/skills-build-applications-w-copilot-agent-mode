from django.test import TestCase
from .models import User, Team, Activity, Leaderboard, Workout

class ModelTests(TestCase):
    def setUp(self):
        self.team = Team.objects.create(name='Marvel')
        self.user = User.objects.create_user(username='IronMan', email='tony@marvel.com', password='password', team='Marvel')
        self.activity = Activity.objects.create(user=self.user, activity_type='Running', duration=30, team='Marvel')
        self.leaderboard = Leaderboard.objects.create(team='Marvel', points=100)
        self.workout = Workout.objects.create(name='Hero HIIT', description='Intense workout', suggested_for='Marvel')

    def test_user(self):
        self.assertEqual(self.user.email, 'tony@marvel.com')

    def test_team(self):
        self.assertEqual(self.team.name, 'Marvel')

    def test_activity(self):
        self.assertEqual(self.activity.activity_type, 'Running')

    def test_leaderboard(self):
        self.assertEqual(self.leaderboard.points, 100)

    def test_workout(self):
        self.assertEqual(self.workout.name, 'Hero HIIT')
