# MTI Shop - Django Oscar & Wagtail E-commerce Platform

This is an e-commerce platform built with Django Oscar (for e-commerce functionality) and Wagtail CMS.

## Deploying to Render

This project is configured for deployment to [Render](https://render.com), a cloud platform that provides easy deployment for web applications.

### Deployment Steps:

1. **Prepare your GitHub repository**:
   - Push this code to a GitHub repository
   - Make sure all files are committed, including the `render.yaml` file

2. **Connect to Render**:
   - Sign up/Sign in to your [Render account](https://dashboard.render.com/)
   - Click "New +" and select "Web Service"
   - Connect your GitHub account and select your repository

3. **Configure the deployment**:
   - Environment: Python
   - Build Command: `pip install -r requirements.txt && python manage.py collectstatic --noinput --settings=mti.settings.production`
   - Start Command: `gunicorn mti.wsgi:application --bind 0.0.0:$PORT`
   - Environment Variables:
     - `DJANGO_SETTINGS_MODULE`: `mti.settings.production`
     - `DEBUG`: `False`
     - `SECRET_KEY`: (generate a new one or let Render generate it)

4. **Automatic Database Setup**:
   - The `render.yaml` file includes a PostgreSQL database that will be created automatically
   - Environment variables will be configured to connect the web service to the database

5. **Review and Deploy**:
   - Check the configuration settings
   - Click "Create Web Service"
   - Render will automatically build and deploy your application

### Configuration Details:

- **Database**: PostgreSQL (via Render's database service)
- **Static Files**: Handled automatically by the build process
- **Environment Variables**: Managed through Render dashboard
- **Port Configuration**: The application will automatically use Render's PORT environment variable

### Important Notes:

- The application uses SQLite locally but will connect to PostgreSQL in production
- Static files are collected during the build process
- The `render.yaml` file defines the infrastructure as code
- The Django settings in `mti/settings/production.py` handle production configurations

### Post-Deployment:

After deployment, you should:
1. Run initial database migrations (this happens automatically on first deploy)
2. Create a superuser account to access the admin panel
3. Configure your domain if needed

### Environment Variables Configuration:

For local development, create a `.env` file based on the `.env.example` file:

```bash
cp .env.example .env
```

Then update the values in `.env` with your local development settings.

For Render deployment, you don't need a .env file - the environment variables are set through the Render dashboard.

### Troubleshooting:

- Check the Render logs if you encounter issues
- Verify that your environment variables are set correctly
- Ensure the database connection is working properly

Your application should be accessible at the URL provided by Render after successful deployment.