from django.db import models

class Complaint(models.Model):
    photo = models.ImageField(upload_to='images/')
    description = models.TextField(max_length=1000,blank=True,null=True)

    status = models.CharField(
        max_length=20,
        choices=[
            ('PENDING', 'Pending'),
            ('IN_PROGRESS', 'In Progress'),
            ('RESOLVED', 'Resolved'),
        ],
        default='PENDING'
    )

    solution = models.TextField(
        blank=True,
        null=True
    )
    predicted_category = models.CharField(max_length=100, blank=True, null=True)
    confidence_score = models.FloatField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    def save(self, *args, **kwargs):
        # Check if trying to resolve without solution
        if self.status == 'RESOLVED' and not self.solution:
            # Do not save, just print/log a message
            print(f"Cannot mark Complaint(id={self.id}) as RESOLVED without a solution")
            return  # skip saving
        super().save(*args, **kwargs)
