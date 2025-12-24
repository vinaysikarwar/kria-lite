from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import BlogPost, Category, Tag, Comment
from datetime import datetime, timedelta
import random


class Command(BaseCommand):
    help = 'Create sample blog posts to demonstrate Kria Lite Editor functionality'

    def add_arguments(self, parser):
        parser.add_argument(
            '--posts',
            type=int,
            default=10,
            help='Number of blog posts to create (default: 10)'
        )
        parser.add_argument(
            '--comments',
            type=int,
            default=25,
            help='Number of comments to create (default: 25)'
        )

    def handle(self, *args, **options):
        self.stdout.write('Creating sample blog data...')
        
        # Create superuser if doesn't exist
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'is_staff': True,
                'is_superuser': True,
                'first_name': 'Admin',
                'last_name': 'User'
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('Created admin user (username: admin, password: admin123)'))

        # Create some sample users
        sample_users = []
        for i in range(3):
            user, created = User.objects.get_or_create(
                username=f'author{i+1}',
                defaults={
                    'email': f'author{i+1}@example.com',
                    'first_name': f'Author',
                    'last_name': f'{i+1}',
                    'is_staff': True
                }
            )
            if created:
                user.set_password('password123')
                user.save()
            sample_users.append(user)
        
        # Add admin to authors list
        sample_users.append(admin_user)

        # Create categories
        categories_data = [
            {
                'name': 'Technology', 
                'description': 'Latest in tech, programming, and digital innovation',
                'color': '#3498db'
            },
            {
                'name': 'Web Development', 
                'description': 'Frontend, backend, and full-stack development',
                'color': '#e74c3c'
            },
            {
                'name': 'Django', 
                'description': 'Django framework tutorials and best practices',
                'color': '#2ecc71'
            },
            {
                'name': 'JavaScript', 
                'description': 'JavaScript, React, Vue, and modern web technologies',
                'color': '#f39c12'
            },
            {
                'name': 'Tools & Productivity', 
                'description': 'Development tools, productivity tips, and workflows',
                'color': '#9b59b6'
            },
        ]
        
        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            categories.append(category)
        
        self.stdout.write(f'Created {len(categories)} categories')

        # Create tags
        tags_data = [
            'python', 'django', 'javascript', 'html', 'css', 'react', 'vue', 
            'nodejs', 'tutorial', 'beginner', 'advanced', 'tips', 'best-practices',
            'performance', 'security', 'testing', 'deployment', 'api', 'database',
            'frontend', 'backend', 'fullstack', 'opensource'
        ]
        
        tags = []
        for tag_name in tags_data:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            tags.append(tag)
        
        self.stdout.write(f'Created {len(tags)} tags')

        # Sample blog post content using Kria Editor features
        sample_posts = [
            {
                'title': 'Getting Started with Kria Lite Editor',
                'excerpt': '''<p>Discover the power of <strong>Kria Lite Editor</strong> - a lightweight, feature-rich WYSIWYG editor for modern web applications.</p>
                <p>In this comprehensive guide, we'll explore how to integrate and customize this amazing editor.</p>''',
                'content': '''<h2>Welcome to Kria Lite Editor</h2>
                
                <p>The <strong>Kria Lite Editor</strong> is a revolutionary WYSIWYG editor designed for modern web applications. With its lightweight architecture and powerful features, it's the perfect choice for content management systems, blogs, and any application requiring rich text editing.</p>
                
                <h3>🌟 Key Features</h3>
                <ul>
                    <li><strong>Zero Dependencies</strong> - Pure vanilla JavaScript, no external libraries required</li>
                    <li><strong>Lightweight</strong> - Only 3-6KB minified and gzipped</li>
                    <li><strong>Mobile Friendly</strong> - Responsive design that works on all devices</li>
                    <li><strong>Extensible</strong> - Easy to customize and extend with plugins</li>
                    <li><strong>Accessible</strong> - Built with accessibility in mind</li>
                </ul>
                
                <h3>📝 Rich Text Formatting</h3>
                <p>The editor supports all standard formatting options:</p>
                <ul>
                    <li><strong>Bold</strong> and <em>italic</em> text</li>
                    <li><u>Underline</u> and <s>strikethrough</s></li>
                    <li>Multiple heading levels</li>
                    <li>Ordered and unordered lists</li>
                    <li>Links and images</li>
                    <li>Code blocks and inline code</li>
                </ul>
                
                <h3>🔧 Easy Integration</h3>
                <p>Integration with Django is straightforward:</p>
                <pre><code>from django_kria_editor.fields import KriaEditorField

class BlogPost(models.Model):
    content = KriaEditorField()
</code></pre>
                
                <blockquote>
                    <p>"Kria Lite Editor has transformed our content creation workflow. It's fast, reliable, and incredibly easy to use." - <em>Happy Developer</em></p>
                </blockquote>
                
                <h3>🚀 Get Started Today</h3>
                <p>Ready to enhance your web application with rich text editing? Check out our <a href="#docs">documentation</a> and start building amazing content experiences!</p>''',
                'category': 'Technology',
                'tags': ['kria-editor', 'wysiwyg', 'javascript', 'django', 'tutorial'],
                'status': 'published',
                'featured': True
            },
            {
                'title': 'Advanced Django Forms with Rich Text Fields',
                'excerpt': '''<p>Learn how to create powerful Django forms using <strong>Kria Editor</strong> fields for rich content creation.</p>
                <p>We'll cover field customization, validation, and advanced techniques.</p>''',
                'content': '''<h2>Building Advanced Django Forms</h2>
                
                <p>Django forms are the backbone of web application user interfaces. When combined with rich text editors like <strong>Kria Lite Editor</strong>, they become powerful tools for content creation and management.</p>
                
                <h3>📋 Form Field Configuration</h3>
                <p>The Kria Editor provides flexible field configuration options:</p>
                
                <pre><code>from django_kria_editor.fields import KriaEditorField

class ArticleForm(forms.ModelForm):
    content = KriaEditorField(
        widget=KriaEditorWidget(attrs={
            'height': 400,
            'toolbar_config': 'full',
            'placeholder': 'Write your article...'
        })
    )
</code></pre>
                
                <h3>⚙️ Widget Customization</h3>
                <p>You can customize the editor's appearance and behavior:</p>
                <ul>
                    <li><strong>Height and width</strong> - Control editor dimensions</li>
                    <li><strong>Toolbar configuration</strong> - Choose which tools to display</li>
                    <li><strong>Themes</strong> - Light, dark, or custom themes</li>
                    <li><strong>Plugins</strong> - Enable/disable specific features</li>
                </ul>
                
                <h3>✅ Content Validation</h3>
                <p>Ensure content quality with built-in validation:</p>
                <ul>
                    <li>HTML sanitization</li>
                    <li>Maximum length validation</li>
                    <li>Required field validation</li>
                    <li>Custom validation rules</li>
                </ul>
                
                <blockquote>
                    <p><strong>Pro Tip:</strong> Use different editor configurations for different content types. For example, use a minimal toolbar for comments and a full toolbar for articles.</p>
                </blockquote>
                
                <h3>🎨 Styling and Themes</h3>
                <p>The editor supports custom CSS for seamless integration with your site's design. You can create custom themes or modify existing ones to match your brand.</p>
                
                <h3>📱 Mobile Optimization</h3>
                <p>The editor is fully responsive and provides an excellent experience on mobile devices. Touch gestures and mobile-specific UI adaptations ensure users can create content anywhere.</p>''',
                'category': 'Django',
                'tags': ['django', 'forms', 'kria-editor', 'web-development', 'advanced'],
                'status': 'published',
                'featured': True
            },
            {
                'title': 'JavaScript Performance Optimization Techniques',
                'excerpt': '''<p>Boost your web application performance with these proven <strong>JavaScript optimization techniques</strong>.</p>
                <p>From code splitting to lazy loading, we cover all the essential strategies.</p>''',
                'content': '''<h2>Optimizing JavaScript Performance</h2>
                
                <p>Performance is crucial for modern web applications. Users expect fast, responsive interfaces, and JavaScript plays a key role in delivering that experience.</p>
                
                <h3>🚀 Code Optimization Strategies</h3>
                
                <h4>1. Minimize Bundle Size</h4>
                <ul>
                    <li><strong>Tree shaking</strong> - Remove unused code</li>
                    <li><strong>Code splitting</strong> - Load code on demand</li>
                    <li><strong>Minification</strong> - Compress JavaScript files</li>
                    <li><strong>Gzip compression</strong> - Server-side compression</li>
                </ul>
                
                <h4>2. Lazy Loading</h4>
                <p>Load resources only when needed:</p>
                <pre><code>// Lazy load modules
const loadEditor = async () => {
    const { KriaEditor } = await import('./kria-editor.js');
    return new KriaEditor();
};

// Lazy load images
const img = document.querySelector('img[data-src]');
img.src = img.dataset.src;
</code></pre>
                
                <h4>3. Event Optimization</h4>
                <ul>
                    <li><strong>Event delegation</strong> - Use fewer event listeners</li>
                    <li><strong>Debouncing</strong> - Limit function execution frequency</li>
                    <li><strong>Throttling</strong> - Control function execution rate</li>
                </ul>
                
                <h3>📊 Performance Monitoring</h3>
                <p>Use browser dev tools and performance APIs to monitor your application:</p>
                
                <pre><code>// Measure performance
const start = performance.now();
// Your code here
const end = performance.now();
console.log(`Execution time: ${end - start}ms`);
</code></pre>
                
                <h3>🔧 Memory Management</h3>
                <p>Prevent memory leaks and optimize memory usage:</p>
                <ul>
                    <li>Remove event listeners when not needed</li>
                    <li>Clear timers and intervals</li>
                    <li>Avoid global variables</li>
                    <li>Use WeakMap and WeakSet for weak references</li>
                </ul>
                
                <blockquote>
                    <p><strong>Remember:</strong> Measure first, optimize second. Use profiling tools to identify actual bottlenecks before optimizing.</p>
                </blockquote>''',
                'category': 'JavaScript',
                'tags': ['javascript', 'performance', 'optimization', 'web-development', 'best-practices'],
                'status': 'published',
                'featured': False
            },
            {
                'title': 'Building Responsive Web Components',
                'excerpt': '''<p>Create reusable, responsive web components that work across different devices and screen sizes.</p>
                <p>Learn modern CSS techniques and JavaScript patterns for component development.</p>''',
                'content': '''<h2>Modern Web Component Development</h2>
                
                <p>Web components are the future of web development. They provide encapsulation, reusability, and interoperability across different frameworks and libraries.</p>
                
                <h3>🏗️ Component Architecture</h3>
                <p>A well-designed component should be:</p>
                <ul>
                    <li><strong>Self-contained</strong> - All styles and behavior included</li>
                    <li><strong>Configurable</strong> - Accept props and options</li>
                    <li><strong>Accessible</strong> - Follow WCAG guidelines</li>
                    <li><strong>Testable</strong> - Easy to unit test</li>
                </ul>
                
                <h3>📱 Responsive Design Principles</h3>
                <p>Make your components work on all devices:</p>
                
                <pre><code>/* Mobile-first approach */
.component {
    padding: 1rem;
    font-size: 1rem;
}

/* Tablet */
@media (min-width: 768px) {
    .component {
        padding: 1.5rem;
        font-size: 1.1rem;
    }
}

/* Desktop */
@media (min-width: 1024px) {
    .component {
        padding: 2rem;
        font-size: 1.2rem;
    }
}
</code></pre>
                
                <h3>🎨 CSS Grid and Flexbox</h3>
                <p>Use modern CSS layout techniques:</p>
                <ul>
                    <li><strong>CSS Grid</strong> - For two-dimensional layouts</li>
                    <li><strong>Flexbox</strong> - For one-dimensional layouts</li>
                    <li><strong>Container queries</strong> - Component-based responsive design</li>
                </ul>
                
                <h3>⚡ Performance Considerations</h3>
                <p>Optimize your components for performance:</p>
                <ul>
                    <li>Use CSS transforms for animations</li>
                    <li>Minimize reflows and repaints</li>
                    <li>Implement virtual scrolling for large lists</li>
                    <li>Use requestAnimationFrame for smooth animations</li>
                </ul>
                
                <blockquote>
                    <p><strong>Best Practice:</strong> Always test your components on real devices, not just browser dev tools. Actual device performance can vary significantly.</p>
                </blockquote>''',
                'category': 'Web Development',
                'tags': ['web-components', 'responsive-design', 'css', 'javascript', 'frontend'],
                'status': 'published',
                'featured': False
            },
            {
                'title': 'Securing Your Web Applications: A Comprehensive Guide',
                'excerpt': '''<p>Learn essential <strong>web security</strong> practices to protect your applications from common vulnerabilities.</p>
                <p>We cover OWASP Top 10, authentication, and data protection strategies.</p>''',
                'content': '''<h2>Web Application Security Fundamentals</h2>
                
                <p>Security should be a primary concern for every web developer. With cyber threats constantly evolving, it's crucial to implement robust security measures from the ground up.</p>
                
                <h3>🛡️ OWASP Top 10 Vulnerabilities</h3>
                <p>The most critical web application security risks:</p>
                
                <ol>
                    <li><strong>Injection</strong> - SQL, NoSQL, OS injection attacks</li>
                    <li><strong>Broken Authentication</strong> - Session management flaws</li>
                    <li><strong>Sensitive Data Exposure</strong> - Inadequate data protection</li>
                    <li><strong>XML External Entities (XXE)</strong> - XML processing vulnerabilities</li>
                    <li><strong>Broken Access Control</strong> - Authorization failures</li>
                </ol>
                
                <h3>🔐 Authentication Best Practices</h3>
                <ul>
                    <li><strong>Multi-factor authentication</strong> - Additional security layers</li>
                    <li><strong>Strong password policies</strong> - Complexity requirements</li>
                    <li><strong>Secure session management</strong> - Proper token handling</li>
                    <li><strong>Account lockout mechanisms</strong> - Brute force protection</li>
                </ul>
                
                <h3>🔒 Data Protection</h3>
                <p>Protect sensitive information:</p>
                <pre><code>// Encrypt sensitive data
const crypto = require('crypto');
const algorithm = 'aes-256-gcm';

function encrypt(text, key) {
    const iv = crypto.randomBytes(16);
    const cipher = crypto.createCipher(algorithm, key, iv);
    // ... encryption logic
}
</code></pre>
                
                <h3>🌐 HTTPS and Transport Security</h3>
                <ul>
                    <li>Always use HTTPS in production</li>
                    <li>Implement HSTS headers</li>
                    <li>Use secure cookie flags</li>
                    <li>Configure CSP headers</li>
                </ul>
                
                <h3>🚨 Security Headers</h3>
                <p>Implement essential security headers:</p>
                <pre><code># Example security headers
Content-Security-Policy: default-src 'self'
X-Frame-Options: DENY
X-Content-Type-Options: nosniff
Strict-Transport-Security: max-age=31536000
</code></pre>
                
                <blockquote>
                    <p><strong>Security Tip:</strong> Regularly update dependencies and conduct security audits. Use tools like npm audit, snyk, or OWASP ZAP for automated scanning.</p>
                </blockquote>''',
                'category': 'Technology',
                'tags': ['security', 'web-development', 'owasp', 'authentication', 'best-practices'],
                'status': 'published',
                'featured': False
            }
        ]

        # Create additional posts with Lorem Ipsum style content
        additional_posts = [
            {
                'title': 'The Future of Web Development: Trends to Watch',
                'category': 'Technology',
                'tags': ['trends', 'web-development', 'future', 'technology'],
                'featured': False
            },
            {
                'title': 'Django REST Framework: Building Powerful APIs',
                'category': 'Django',
                'tags': ['django', 'api', 'rest', 'backend'],
                'featured': False
            },
            {
                'title': 'CSS Grid vs Flexbox: When to Use Which',
                'category': 'Web Development',
                'tags': ['css', 'grid', 'flexbox', 'layout'],
                'featured': False
            },
            {
                'title': 'Testing Strategies for Modern Web Applications',
                'category': 'Tools & Productivity',
                'tags': ['testing', 'quality-assurance', 'best-practices'],
                'featured': False
            },
            {
                'title': 'Optimizing Database Queries in Django',
                'category': 'Django',
                'tags': ['django', 'database', 'optimization', 'performance'],
                'featured': False
            }
        ]

        # Generate sample content for additional posts
        for post_data in additional_posts:
            post_data['excerpt'] = f'''<p>This is an informative article about <strong>{post_data['title'].lower()}</strong>.</p>
            <p>We'll explore key concepts, best practices, and practical examples to help you master this topic.</p>'''
            
            post_data['content'] = f'''<h2>{post_data['title']}</h2>
            
            <p>Welcome to this comprehensive guide on {post_data['title'].lower()}. This article will provide you with valuable insights and practical knowledge.</p>
            
            <h3>📚 What You'll Learn</h3>
            <ul>
                <li>Core concepts and principles</li>
                <li>Best practices and common patterns</li>
                <li>Real-world examples and use cases</li>
                <li>Tips for implementation and optimization</li>
            </ul>
            
            <h3>🎯 Key Benefits</h3>
            <p>By mastering these concepts, you'll be able to:</p>
            <ul>
                <li><strong>Improve</strong> your development workflow</li>
                <li><strong>Build</strong> more efficient applications</li>
                <li><strong>Solve</strong> complex problems with confidence</li>
                <li><strong>Stay</strong> current with industry standards</li>
            </ul>
            
            <blockquote>
                <p><strong>Expert Tip:</strong> The key to mastering any technology is consistent practice and staying updated with the latest developments in the field.</p>
            </blockquote>
            
            <h3>🚀 Getting Started</h3>
            <p>Ready to dive deeper? Let's explore the fundamental concepts and see how they apply to real-world scenarios.</p>
            
            <p>This topic is essential for modern web development, and understanding it will significantly enhance your skills as a developer.</p>'''
            
            post_data['status'] = 'published'

        # Combine all posts
        all_posts = sample_posts + additional_posts

        # Create blog posts
        created_posts = []
        for i, post_data in enumerate(all_posts[:options['posts']]):
            # Get or create category
            category = None
            if post_data.get('category'):
                category = Category.objects.filter(name=post_data['category']).first()
            
            # Create the post
            post = BlogPost.objects.create(
                title=post_data['title'],
                excerpt=post_data['excerpt'],
                content=post_data['content'],
                author=random.choice(sample_users),
                category=category,
                status=post_data['status'],
                featured=post_data.get('featured', False),
                published_at=datetime.now() - timedelta(days=random.randint(1, 30)),
                view_count=random.randint(10, 1000)
            )
            
            # Add tags
            if 'tags' in post_data:
                post_tags = Tag.objects.filter(name__in=post_data['tags'])
                post.tags.set(post_tags)
            
            created_posts.append(post)
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(created_posts)} blog posts'))

        # Create sample comments
        comment_samples = [
            {
                'author_name': 'John Developer',
                'author_email': 'john@example.com',
                'content': '<p>Great article! This really helped me understand the concepts better.</p><p>Thanks for sharing your expertise! 👏</p>'
            },
            {
                'author_name': 'Sarah Wilson',
                'author_email': 'sarah@example.com',
                'content': '<p>Very informative post. I particularly liked the <strong>practical examples</strong>.</p><p>Looking forward to more content like this!</p>'
            },
            {
                'author_name': 'Mike Chen',
                'author_email': 'mike@example.com',
                'content': '<p>Excellent explanation! The step-by-step approach makes it easy to follow.</p>'
            },
            {
                'author_name': 'Emma Rodriguez',
                'author_email': 'emma@example.com',
                'content': '<p>This is exactly what I was looking for. <em>Bookmarked for future reference!</em></p>'
            },
            {
                'author_name': 'David Kim',
                'author_email': 'david@example.com',
                'content': '<p>Thanks for the detailed tutorial. The code examples are very helpful.</p><p>Can you write more about advanced topics?</p>'
            }
        ]

        comments_created = 0
        for _ in range(options['comments']):
            if created_posts:
                comment_data = random.choice(comment_samples)
                Comment.objects.create(
                    post=random.choice(created_posts),
                    author_name=comment_data['author_name'],
                    author_email=comment_data['author_email'],
                    content=comment_data['content'],
                    is_approved=random.choice([True, True, True, False])  # 75% approved
                )
                comments_created += 1

        self.stdout.write(self.style.SUCCESS(f'Created {comments_created} comments'))

        # Summary
        self.stdout.write(
            self.style.SUCCESS(
                f'\n✅ Blog data created successfully!\n'
                f'📝 {len(created_posts)} blog posts\n'
                f'📂 {len(categories)} categories\n'
                f'🏷️  {len(tags)} tags\n'
                f'💬 {comments_created} comments\n\n'
                f'🔗 Admin login: http://localhost:8000/admin/\n'
                f'👤 Username: admin\n'
                f'🔑 Password: admin123\n'
            )
        )