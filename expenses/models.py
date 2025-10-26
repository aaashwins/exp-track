from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
    user = models.ForeignKey(User, null=True, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    amount = models.FloatField()
    date = models.DateField()
    
    # Category choices
    CATEGORY_CHOICES = [
        # Housing
        ('Rent / Mortgage', 'Rent / Mortgage'),
        ('Property Taxes', 'Property Taxes'),
        ('Home Insurance', 'Home Insurance'),
        ('Maintenance / Repairs', 'Maintenance / Repairs'),
        ('Utilities', 'Utilities (Electricity, Water, Gas)'),

        # Transportation
        ('Fuel / Gas', 'Fuel / Gas'),
        ('Public Transport', 'Public Transport (Bus, Metro, Taxi)'),
        ('Vehicle Insurance', 'Vehicle Insurance'),
        ('Vehicle Maintenance', 'Vehicle Maintenance'),
        ('Car Loan / Lease Payments', 'Car Loan / Lease Payments'),
        ('Parking / Tolls', 'Parking / Tolls'),

        # Food & Groceries
        ('Groceries', 'Groceries'),
        ('Dining Out', 'Dining Out / Restaurants'),
        ('Coffee / Snacks', 'Coffee / Snacks'),

        # Healthcare
        ('Doctor Visits', 'Doctor / Specialist Visits'),
        ('Medicines', 'Medicines / Prescriptions'),
        ('Health Insurance', 'Health Insurance'),
        ('Dental / Eye Care', 'Dental / Eye Care'),
        ('Fitness / Gym', 'Fitness / Gym Memberships'),

        # Personal & Lifestyle
        ('Clothing / Shoes', 'Clothing / Shoes'),
        ('Haircuts / Grooming', 'Haircuts / Grooming'),
        ('Subscriptions', 'Subscriptions (Netflix, Spotify, etc.)'),
        ('Hobbies / Entertainment', 'Hobbies & Entertainment'),

        # Education & Self-Development
        ('Courses / Training', 'Courses / Training'),
        ('Books / eBooks', 'Books / eBooks'),
        ('School / College Fees', 'School / College Fees'),
        ('Online Learning', 'Online Learning Platforms'),

        # Finance & Insurance
        ('Bank Fees', 'Bank Fees'),
        ('Loan Payments', 'Loan Payments'),
        ('Credit Card Payments', 'Credit Card Payments'),
        ('Investments', 'Investment Contributions'),
        ('Life / Other Insurance', 'Life / Other Insurance'),

        # Communication & Technology
        ('Internet / Wi-Fi', 'Internet / Wi-Fi'),
        ('Mobile Phone / Plans', 'Mobile Phone / Plans'),
        ('Gadgets / Devices', 'Gadgets / Devices'),

        # Travel & Vacation
        ('Flights / Train / Bus', 'Flights / Train / Bus'),
        ('Hotels / Accommodation', 'Hotels / Accommodation'),
        ('Travel Insurance', 'Travel Insurance'),
        ('Sightseeing / Activities', 'Sightseeing / Activities'),

        # Gifts & Donations
        ('Charitable Donations', 'Charitable Donations'),
        ('Gifts', 'Gifts for Family / Friends'),
        ('Special Occasions', 'Special Occasions'),

        # Miscellaneous
        ('Pet Expenses', 'Pet Expenses'),
        ('Office Supplies', 'Office Supplies'),
        ('Unexpected Expenses', 'Unexpected Expenses / Emergency Fund'),
    ]

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    
    def __str__(self):
        return f"{self.title} - {self.category} - {self.amount}"