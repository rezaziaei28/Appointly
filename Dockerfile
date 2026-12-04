# import python
FROM python:3.13

# Set the working directory inside the container
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Upgrade pip
RUN pip install --upgrade pip

# Copy requirements first (for better caching)
COPY requirements.txt /app/

# Install dependencies
# Use Chabokan mirror because Docker Hub and PyPI are not available in Iran
# Remove this and use the default PyPI when you have a DNS
RUN pip install -r requirements.txt


# Copy the rest of the project
COPY core /app/

# Expose port
EXPOSE 8000

# Run Django development server
# Run migrations, collect static files, and start server
# CMD python manage.py migrate && \
#     python manage.py collectstatic --noinput && \
#     sh -c "python manage.py runserver 0.0.0.0:${PORT:-8000}"

# Create media directory
RUN mkdir -p /app/media/doctors

CMD python manage.py migrate && \
    python manage.py collectstatic --noinput && \
    python manage.py shell -c "from accounts.models import User; phone='09123456789'; password='Admin@123456'; User.objects.filter(phone_number=phone).exists() or User.objects.create_superuser(phone_number=phone, password=password)" && \
    sh -c "python manage.py runserver 0.0.0.0:${PORT:-8000}"
