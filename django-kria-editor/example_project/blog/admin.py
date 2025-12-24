from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from django_kria_editor.admin import KriaEditorAdminMixin
from .models import BlogPost, Category, Tag, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'colored_name', 'post_count', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at',)
    
    def colored_name(self, obj):
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 3px;">{}</span>',
            obj.color,
            obj.name
        )
    colored_name.short_description = 'Category'
    
    def post_count(self, obj):
        count = obj.blogpost_set.count()
        return format_html(
            '<a href="{}?category__id__exact={}">{} posts</a>',
            reverse('admin:blog_blogpost_changelist'),
            obj.id,
            count
        )
    post_count.short_description = 'Posts'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'post_count', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at',)
    
    def post_count(self, obj):
        count = obj.blogpost_set.count()
        return format_html(
            '<a href="{}?tags__id__exact={}">{} posts</a>',
            reverse('admin:blog_blogpost_changelist'),
            obj.id,
            count
        )
    post_count.short_description = 'Posts'


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('author_name', 'author_email', 'created_at')
    fields = ('author_name', 'author_email', 'content', 'is_approved', 'created_at')
    
    def has_add_permission(self, request, obj=None):
        return False


@admin.register(BlogPost)
class BlogPostAdmin(KriaEditorAdminMixin, admin.ModelAdmin):
    """
    Blog Post Admin with Kria Editor integration
    Uses different editor versions for different fields:
    - excerpt: basic version (simple formatting)
    - content: advanced version (full features)
    """
    
    # Configure Kria Editor for different fields
    kria_editor_fields = {
        'excerpt': {
            'version': 'basic',
            'height': 200,
            'toolbar_config': 'minimal',
            'placeholder': 'Write a compelling excerpt...'
        },
        'content': {
            'version': 'advanced',
            'height': 500,
            'toolbar_config': 'full',
            'placeholder': 'Write your blog post content here...',
            'enable_autosave': True,
            'autosave_interval': 30000  # 30 seconds
        }
    }
    
    list_display = (
        'title', 
        'author', 
        'category_badge', 
        'status_badge', 
        'featured_badge',
        'view_count',
        'comment_count',
        'published_at',
        'updated_at'
    )
    
    list_filter = (
        'status', 
        'featured', 
        'category', 
        'tags',
        'created_at',
        'published_at',
        'allow_comments'
    )
    
    search_fields = ('title', 'content', 'author__username', 'meta_title')
    
    prepopulated_fields = {'slug': ('title',)}
    
    readonly_fields = (
        'created_at', 
        'updated_at', 
        'view_count',
        'reading_time_display',
        'word_count_display',
        'content_preview'
    )
    
    filter_horizontal = ('tags',)
    
    date_hierarchy = 'published_at'
    
    list_per_page = 20
    
    actions = ['publish_posts', 'unpublish_posts', 'feature_posts', 'unfeature_posts']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'author', 'status', 'featured')
        }),
        ('Content', {
            'fields': ('excerpt', 'content'),
            'description': 'Use the Kria Editor to create rich content with images, links, and formatting.'
        }),
        ('Organization', {
            'fields': ('category', 'tags'),
            'classes': ('collapse',)
        }),
        ('SEO & Meta', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('allow_comments', 'published_at'),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('reading_time_display', 'word_count_display', 'view_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
        ('Preview', {
            'fields': ('content_preview',),
            'classes': ('collapse',)
        })
    )
    
    inlines = [CommentInline]
    
    def category_badge(self, obj):
        if obj.category:
            return format_html(
                '<span style="background-color: {}; color: white; padding: 2px 6px; border-radius: 3px; font-size: 11px;">{}</span>',
                obj.category.color,
                obj.category.name
            )
        return '-'
    category_badge.short_description = 'Category'
    
    def status_badge(self, obj):
        colors = {
            'draft': '#6c757d',
            'published': '#28a745', 
            'archived': '#ffc107'
        }
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 6px; border-radius: 3px; font-size: 11px;">{}</span>',
            colors.get(obj.status, '#6c757d'),
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def featured_badge(self, obj):
        if obj.featured:
            return format_html(
                '<span style="color: #ffc107;">⭐ Featured</span>'
            )
        return '-'
    featured_badge.short_description = 'Featured'
    
    def comment_count(self, obj):
        count = obj.comments.count()
        approved_count = obj.comments.filter(is_approved=True).count()
        return format_html(
            '<a href="{}?post__id__exact={}">{} ({} approved)</a>',
            reverse('admin:blog_comment_changelist'),
            obj.id,
            count,
            approved_count
        )
    comment_count.short_description = 'Comments'
    
    def reading_time_display(self, obj):
        return obj.reading_time
    reading_time_display.short_description = 'Reading Time'
    
    def word_count_display(self, obj):
        import re
        from django.utils.html import strip_tags
        text = strip_tags(obj.content)
        word_count = len(re.findall(r'\w+', text))
        return f"{word_count:,} words"
    word_count_display.short_description = 'Word Count'
    
    def content_preview(self, obj):
        from django.utils.html import strip_tags
        preview = strip_tags(obj.content)[:200] + "..." if len(strip_tags(obj.content)) > 200 else strip_tags(obj.content)
        return format_html('<div style="max-width: 500px; line-height: 1.4;">{}</div>', preview)
    content_preview.short_description = 'Content Preview'
    
    # Custom actions
    def publish_posts(self, request, queryset):
        updated = queryset.update(status='published')
        self.message_user(request, f'{updated} posts were successfully published.')
    publish_posts.short_description = "Publish selected posts"
    
    def unpublish_posts(self, request, queryset):
        updated = queryset.update(status='draft')
        self.message_user(request, f'{updated} posts were moved to draft.')
    unpublish_posts.short_description = "Move selected posts to draft"
    
    def feature_posts(self, request, queryset):
        updated = queryset.update(featured=True)
        self.message_user(request, f'{updated} posts were featured.')
    feature_posts.short_description = "Feature selected posts"
    
    def unfeature_posts(self, request, queryset):
        updated = queryset.update(featured=False)
        self.message_user(request, f'{updated} posts were unfeatured.')
    unfeature_posts.short_description = "Unfeature selected posts"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """
    Comment Admin with Kria Editor for content
    Uses basic editor version for simple formatting
    """
    
    list_display = ('post_title', 'author_name', 'author_email', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'created_at', 'post')
    search_fields = ('author_name', 'author_email', 'content', 'post__title')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    
    actions = ['approve_comments', 'unapprove_comments']
    
    fieldsets = (
        ('Comment Details', {
            'fields': ('post', 'author_name', 'author_email', 'author_website')
        }),
        ('Content', {
            'fields': ('content',),
            'description': 'Comment content with basic formatting support.'
        }),
        ('Moderation', {
            'fields': ('is_approved', 'created_at')
        })
    )
    
    def post_title(self, obj):
        return format_html(
            '<a href="{}">{}</a>',
            reverse('admin:blog_blogpost_change', args=[obj.post.id]),
            obj.post.title
        )
    post_title.short_description = 'Blog Post'
    
    def approve_comments(self, request, queryset):
        updated = queryset.update(is_approved=True)
        self.message_user(request, f'{updated} comments were approved.')
    approve_comments.short_description = "Approve selected comments"
    
    def unapprove_comments(self, request, queryset):
        updated = queryset.update(is_approved=False)
        self.message_user(request, f'{updated} comments were unapproved.')
    unapprove_comments.short_description = "Unapprove selected comments"


# Customize admin site headers
admin.site.site_header = "Kria Lite Blog Admin"
admin.site.site_title = "Kria Lite Blog"
admin.site.index_title = "Welcome to Kria Lite Blog Administration"