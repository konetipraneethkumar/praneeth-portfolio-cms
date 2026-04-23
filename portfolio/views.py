# (We will add the Supabase keys in the next step using .env)
from django.shortcuts import render, redirect
import os
from supabase import create_client
from django.conf import settings
import cloudinary.uploader
from django.core.mail import send_mail

# ==========================================
# 1. INITIALIZATION & HELPERS
# ==========================================

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

def upload_to_cloudinary(request_files, file_key, folder_name, resource_type="image"):
    """Helper function to handle all Cloudinary uploads cleanly."""
    if file_key in request_files:
        try:
            upload_result = cloudinary.uploader.upload(
                request_files[file_key], 
                folder=folder_name,
                resource_type=resource_type
            )
            return upload_result.get('secure_url')
        except Exception as e:
            print(f"Cloudinary upload failed for {file_key}: {e}")
    return None

# ==========================================
# 2. PUBLIC VIEWS
# ==========================================

def home(request):
    # Initialize context with empty lists so the template loops don't break
    context = {
        'profile': None,
        'projects': [],
        'experiences': [],
        'certificates': [],
        'blogs': [],
        'skills': []
    }
    
    try:
        # 1. Fetch Profile
        prof_res = supabase.table("profile").select("*").limit(1).execute()
        if prof_res.data:
            context['profile'] = prof_res.data[0]
        
        # 2. Fetch Projects
        proj_res = supabase.table("projects").select("*").execute()
        context['projects'] = proj_res.data if proj_res.data else []
        
        # 3. Fetch Experience Timeline
        exp_res = supabase.table("experience").select("*").execute()
        context['experiences'] = exp_res.data if exp_res.data else []
        
        # 4. Fetch Certificates
        cert_res = supabase.table("certificates").select("*").execute()
        context['certificates'] = cert_res.data if cert_res.data else []
        
        # 5. Fetch Blogs (Verify column names here if videos still don't show)
        blog_res = supabase.table("blogs").select("*").execute()
        context['blogs'] = blog_res.data if blog_res.data else []

        # 6. Fetch Skills
        skill_res = supabase.table("skills").select("*").execute()
        context['skills'] = skill_res.data if skill_res.data else []
        
    except Exception as e:
        # This will show up in your VS Code terminal if something goes wrong
        print(f"❌ Supabase Retrieval Error: {e}")

    return render(request, 'portfolio/index.html', context)

# ==========================================
# 3. AUTHENTICATION VIEWS
# ==========================================

def admin_login(request):
    error = ""
    if request.method == "POST":
        entered_password = request.POST.get("password")
        if entered_password == settings.ADMIN_PASSWORD:
            request.session['is_admin'] = True
            return redirect('dashboard')
        else:
            error = "Incorrect Credentials. Access Denied."

    return render(request, 'portfolio/login.html', {'error': error})

def admin_logout(request):
    request.session.flush()
    return redirect('home')


# ==========================================
# 4. DASHBOARD & DATA MANAGEMENT
# ==========================================

def dashboard(request):
    if not request.session.get('is_admin'):
        return redirect('admin_login')

    context = {}
    try:
        prof_res = supabase.table("profile").select("*").limit(1).execute()
        context['profile'] = prof_res.data[0] if prof_res.data else None
        
        context['projects'] = supabase.table("projects").select("*").execute().data
        context['experiences'] = supabase.table("experience").select("*").execute().data
        context['certificates'] = supabase.table("certificates").select("*").execute().data
        context['blogs'] = supabase.table("blogs").select("*").execute().data
        context['skills'] = supabase.table("skills").select("*").execute().data # NEW!

    except Exception as e:
        print(f"Error fetching dashboard data: {e}")

    return render(request, 'portfolio/dashboard.html', context)

def manage_profile(request):
    if not request.session.get('is_admin') or request.method != "POST":
        return redirect('admin_login')

    profile_id = request.POST.get("profile_id")
    
    # Handle Image Upload using helper
    new_image_url = upload_to_cloudinary(request.FILES, 'hero_image_file', 'portfolio_profile')
    hero_image_url = new_image_url if new_image_url else request.POST.get("existing_hero_image", "")

    updated_data = {
        "full_name": request.POST.get("full_name"),
        "bio": request.POST.get("bio"),
        "resume_url": request.POST.get("resume_url"),
        "hero_image_url": hero_image_url
        # Removed "skills" text field since it's a separate table now
    }
    
    supabase.table("profile").update(updated_data).eq("id", profile_id).execute()
    return redirect('dashboard')

def manage_project(request):
    if not request.session.get('is_admin') or request.method != "POST":
        return redirect('admin_login')

    action = request.POST.get('action')
    project_id = request.POST.get('project_id')

    if action == 'delete':
        supabase.table("projects").delete().eq("id", project_id).execute()
        return redirect('dashboard')

    # Handle Image Upload using helper
    new_image_url = upload_to_cloudinary(request.FILES, 'image_file', 'portfolio_projects')
    image_url = new_image_url if new_image_url else request.POST.get("existing_image_url", "")

    project_data = {
        "title": request.POST.get("title"),
        "tech_stack": request.POST.get("tech_stack"),
        "github_link": request.POST.get("github_link"),
        "description": request.POST.get("description"),
        "image_url": image_url
    }

    if action == 'add':
        supabase.table("projects").insert(project_data).execute()
    elif action == 'update':
        supabase.table("projects").update(project_data).eq("id", project_id).execute()

    return redirect('dashboard')

def manage_experience(request):
    if not request.session.get('is_admin') or request.method != "POST":
        return redirect('admin_login')

    action = request.POST.get('action')
    exp_id = request.POST.get('exp_id')

    if action == 'delete':
        supabase.table("experience").delete().eq("id", exp_id).execute()
        return redirect('dashboard')

    # Updated to handle start_date and end_date
    exp_data = {
        "role": request.POST.get("role"),
        "company": request.POST.get("company"),
        "start_date": request.POST.get("start_date"),
        "end_date": request.POST.get("end_date"),
        "description": request.POST.get("description"),
    }

    if action == 'add':
        supabase.table("experience").insert(exp_data).execute()
    elif action == 'update':
        supabase.table("experience").update(exp_data).eq("id", exp_id).execute()

    return redirect('dashboard')

def manage_skill(request):
    if not request.session.get('is_admin') or request.method != "POST":
        return redirect('admin_login')

    action = request.POST.get('action')
    skill_id = request.POST.get('skill_id')

    if action == 'delete':
        supabase.table("skills").delete().eq("id", skill_id).execute()
        return redirect('dashboard')

    skill_data = {
        "name": request.POST.get("name"),
        "category": request.POST.get("category"),
    }

    # Inside your manage_skill function...
    
    if action == 'add':
        new_skill = {
            "name": request.POST.get("name"),
            "category": request.POST.get("category"),
            "percentage": request.POST.get("percentage") # <-- ADD THIS LINE
        }
        supabase.table("skills").insert(new_skill).execute()
        
    elif action == 'update':
        updated_data = {
            "name": request.POST.get("name"),
            "category": request.POST.get("category"),
            "percentage": request.POST.get("percentage") # <-- ADD THIS LINE
        }
        supabase.table("skills").update(updated_data).eq("id", skill_id).execute()

    return redirect('dashboard')

def manage_certificate(request):
    if not request.session.get('is_admin') or request.method != "POST":
        return redirect('admin_login')

    action = request.POST.get('action')
    cert_id = request.POST.get('cert_id')

    if action == 'delete':
        supabase.table("certificates").delete().eq("id", cert_id).execute()
        return redirect('dashboard')

    # Handle Image Upload using helper
    new_image_url = upload_to_cloudinary(request.FILES, 'image_file', 'portfolio_certificates')
    image_url = new_image_url if new_image_url else request.POST.get("existing_image_url", "")

    cert_data = {
        "title": request.POST.get("title"),
        "issuer": request.POST.get("issuer"),
        "issue_date": request.POST.get("issue_date"),
        "credential_link": request.POST.get("credential_link"),
        "image_url": image_url
    }

    if action == 'add':
        supabase.table("certificates").insert(cert_data).execute()
    elif action == 'update':
        supabase.table("certificates").update(cert_data).eq("id", cert_id).execute()

    return redirect('dashboard')

def manage_blog(request):
    if not request.session.get('is_admin') or request.method != "POST":
        return redirect('admin_login')

    action = request.POST.get('action')
    blog_id = request.POST.get('blog_id')

    if action == 'delete':
        supabase.table("blogs").delete().eq("id", blog_id).execute()
        return redirect('dashboard')

    # Handle Video Upload using helper (note the resource_type="video")
    new_video_url = upload_to_cloudinary(request.FILES, 'video_file', 'portfolio_videos', resource_type="video")
    video_url = new_video_url if new_video_url else request.POST.get("existing_video_url", "")

    blog_data = {
        "title": request.POST.get("title"),
        "category": request.POST.get("category"),
        "content": request.POST.get("content"),
        "video_url": video_url
    }

    if action == 'add':
        supabase.table("blogs").insert(blog_data).execute()
    elif action == 'update':
        supabase.table("blogs").update(blog_data).eq("id", blog_id).execute()

    return redirect('dashboard')
def submit_contact(request):
    if request.method == "POST":
        # 1. Grab the data the visitor typed into the form
        visitor_name = request.POST.get("name")
        visitor_email = request.POST.get("email")
        message = request.POST.get("message")

        # 2. Format the email you will receive
        subject = f"New Portfolio Message from {visitor_name}"
        
        # We include their email in the body so you know who to reply to!
        body = f"Message from: {visitor_name}\nReply-To: {visitor_email}\n\nMessage:\n{message}"
        
        try:
            # 3. Send the email!
            # send_mail(Subject, Body, From (Server), [To (Your Inbox)])
            send_mail(
                subject, 
                body, 
                settings.EMAIL_HOST_USER, 
                [settings.EMAIL_HOST_USER], 
                fail_silently=False
            )
        except Exception as e:
            print(f"Failed to send email: {e}")

    # 4. Redirect them back to the homepage after sending
    return redirect('home')