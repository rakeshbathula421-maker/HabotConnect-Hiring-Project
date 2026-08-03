from rest_framework import serializers


class StudentOnboardingSerializer(serializers.Serializer):
    first_name = serializers.CharField(
        max_length=50,
        required=True
    )

    last_name = serializers.CharField(
        max_length=50,
        required=True
    )

    age = serializers.IntegerField(
        min_value=3,
        max_value=18
    )

    email = serializers.EmailField()

    phone = serializers.CharField(
        max_length=15
    )

    learning_difficulty = serializers.ChoiceField(
        choices=[
            "Autism",
            "ADHD",
            "Dyslexia",
            "Speech Delay",
            "Other"
        ]
    )

    parent_name = serializers.CharField(
        max_length=100
    )

    city = serializers.CharField(
        max_length=50
    )

    consent = serializers.BooleanField()

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits."
            )
        return value