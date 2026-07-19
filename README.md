#Installation Steps
	▶python -m venv venv
	▶venv\Scripts\activate
	▶python -m pip install django djangorestframework python-dotenv
	▶pip freeze > requirements.txt

	▶python -m django startproject hospitalityapp
	▶cd hospitalityapp
	▶python manage.py startapp venues

##hospitalityapp ➜ setting.py 
	# Application definition

	INSTALLED_APPS = [
		'django.contrib.admin',
		'django.contrib.auth',
		'django.contrib.contenttypes',
		'django.contrib.sessions',
		'django.contrib.messages',
		'django.contrib.staticfiles',
		
		'rest_framework',
		'venues',
	]

#Create Model
	class Venue(models.Model):
		name = models.CharField(max_length=100)
		.....
		.....
	
	▶python manage.py makemigrations	
	▶python manage.py migrate


#serializers.py
	from rest_framework import serializers
	from .models import Venue

	class VenueSerializer(serializers.ModelSerializer):
		class Meta:
			model = Venue
			fields = '__all__'
			
#views.py
	from .models import Venue
	from .serializers import VenueSerializer

	# Create your views here.

	@api_view(['GET'])
	def venue_list(request):
		venues = Venue.objects.all()
		serializer = VenueSerializer(venues, many=True)
		return Response(serializer.data)
		
	@api_view(['POST'])
	..........
	..........
	
#urls.py
	from django.urls import path
	from . import views

	urlpatterns = [
		path('venues/', views.venue_list, name='venue-list'),
	]
	
#admin.py
	from django.contrib import admin
	from .models import Venue

	# Register your models here.
	@admin.register(Venue)
	class VenueAdmin(admin.ModelAdmin):
		list_display = ('name', 'address', 'description', 'event', 'amount', 'time', 'status', 'is_active')

#hospitalityapp ➜ urls.py	
	from django.urls import path, include
	urlpatterns = [
		path('admin/', admin.site.urls),
		path('api/', include('venues.urls')),
	]

	▶python manage.py createsuperuser
	 username: admin
	 password: admin@gmail.com
	 
	▶python manage.py runserver
	  Run: http://127.0.0.1:8000/
		   http://127.0.0.1:8000/api/venues/
		
		