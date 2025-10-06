import csv
from django.core.management.base import BaseCommand
from studentapp.models import Subject, Question, Option

class Command(BaseCommand):
    help = 'Import questions and options from a CSV file.'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to the CSV file to import')

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        count = 0
        skipped = 0
        with open(csv_file, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader, start=2):  # start=2 to account for header row
                try:
                    subject_name = row['subject'].strip()
                    question_text = row['question_text'].strip()
                    option_a = row['option_a'].strip()
                    option_b = row['option_b'].strip()
                    option_c = row['option_c'].strip()
                    option_d = row['option_d'].strip()
                    correct_option = row['correct_option'].strip().lower()

                    # Validate all fields
                    if not all([subject_name, question_text, option_a, option_b, option_c, option_d, correct_option]):
                        self.stdout.write(self.style.WARNING(f"Row {i}: Missing required field(s). Skipping."))
                        skipped += 1
                        continue
                    if correct_option not in ('a', 'b', 'c', 'd'):
                        self.stdout.write(self.style.WARNING(f"Row {i}: Invalid correct_option '{correct_option}'. Must be a, b, c, or d. Skipping."))
                        skipped += 1
                        continue

                    subject, _ = Subject.objects.get_or_create(name=subject_name)
                    # Prevent duplicate questions (same subject and text)
                    question, created = Question.objects.get_or_create(
                        subject=subject,
                        text=question_text,
                        defaults={'marks': 1}
                    )
                    if not created:
                        self.stdout.write(self.style.WARNING(f"Row {i}: Duplicate question for subject '{subject_name}'. Skipping."))
                        skipped += 1
                        continue

                    options = [
                        ('a', option_a),
                        ('b', option_b),
                        ('c', option_c),
                        ('d', option_d),
                    ]
                    for opt_letter, opt_text in options:
                        is_correct = (opt_letter == correct_option)
                        Option.objects.create(question=question, text=opt_text, is_correct=is_correct)
                    count += 1
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f"Row {i}: Exception occurred: {e}. Skipping."))
                    skipped += 1
        self.stdout.write(self.style.SUCCESS(f'Successfully imported {count} questions from {csv_file}'))
        if skipped:
            self.stdout.write(self.style.WARNING(f'Skipped {skipped} row(s) due to errors or duplicates.')) 