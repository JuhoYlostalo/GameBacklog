from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator,MinValueValidator

class Game(models.Model):
    #from rawg external api
    rawg_id = models.IntegerField(unique=True)

    #Game infos
    title = models.CharField(max_length=255, unique=True)
    main_genre = models.CharField(max_length=25)
    release_date = models.DateField()
    expected_playtime = models.PositiveIntegerField(null=True,blank=True)
    meta_critic_score = models.PositiveIntegerField(null=True,blank=True,validators=[MinValueValidator(0),MaxValueValidator(100)])

    #images
    bg_image = models.URLField(unique=True,null=True,blank=True)
    poster_image = models.URLField(unique=True,null=True,blank=True)

    class Meta:
        db_table = "games"
        indexes = [

            models.Index(fields=['rawg_id']),
            models.Index(fields=['title']),
            models.Index(fields=['main_genre']),
            models.Index(fields=['meta_critic_score'])
        ]

    def __str__(self):
        return self.title
        
class UserProfile(models.Model):
    #extra user info / most come from build in User model
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name="profile")
    avatar_url = models.URLField(null=True, blank=True)


    class Meta:
        db_table = "user_profile"

    def __str__(self):
        return self.user.username
    
class UserGames(models.Model):
    #one to many connection table, also tracks users set info on games
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name="users")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="games")
    
    #add users own infos on added games like status, start date, complition time, rating, details  
    class Choices(models.TextChoices):
        PLANNING = "planning_to_play", "Planning"
        PLAYING = "currently_playing", "Playing"
        FINISHED = "finished", "Finished"

    status = models.CharField(max_length=30, choices=Choices.choices)
    start_date = models.DateField(null=True,blank=True)
    completion_time = models.DurationField(null=True,blank=True)
    users_rating = models.PositiveIntegerField(null=True,blank=True,validators=[MinValueValidator(0),MaxValueValidator(100)])
    details = models.TextField(null=True, blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "user_games"
        unique_together = ['user', 'game']
        ordering = ['-added_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['status']),
            models.Index(fields=['users_rating'])
        ]

    def __str__(self):
        return f"{self.user.username} : {self.game.title}"