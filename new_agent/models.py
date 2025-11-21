from django.db import models

class Agent(models.Model):
    agent_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    internal_emp_id = models.CharField(max_length=32, null=True, blank=True)
    designation = models.CharField(max_length=32)
    country_code = models.IntegerField()
    mobile_no = models.CharField(max_length=16)
    email = models.EmailField(max_length=63)
    password = models.CharField(max_length=255)
    unique_code = models.CharField(max_length=255)
    remarks = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)  # Default CURRENT_TIMESTAMP
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    is_active = models.BooleanField(default=False)
    admin_user = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.email})"


    class Meta:
        db_table = "AGENT"
        verbose_name = "Agent"
        verbose_name_plural = "Agents"

