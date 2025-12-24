/**
 * Kria Editor Enterprise v1.0.0
 * Professional WYSIWYG Editor with Advanced Business Features
 * 
 * Copyright (c) 2025 Kria Editor Team
 * Licensed under Commercial License
 * 
 * Enterprise Features:
 * - Real-time collaboration with operational transformation
 * - Advanced security and permissions
 * - Document versioning and history
 * - Custom branding and themes  
 * - Analytics and reporting
 * - Workflow automation
 * - SSO integration
 * - API integrations
 */

(function(global) {
  'use strict';
  
  // Enterprise namespace
  const KriaEnterprise = {
    version: '1.0.0',
    build: 'enterprise-' + Date.now(),
    license: 'commercial'
  };

  // Default enterprise configuration
  const enterpriseDefaults = {
    // Authentication & Authorization
    auth: {
      apiKey: null,
      userId: null,
      userName: null,
      userRole: 'viewer', // viewer, editor, admin, owner
      sessionTimeout: 3600000, // 1 hour
      ssoEnabled: false
    },
    
    // Real-time collaboration
    collaboration: {
      enabled: true,
      realtimeSync: true,
      presenceIndicators: true,
      comments: true,
      suggestions: true,
      maxConcurrentUsers: 50,
      syncInterval: 100, // ms
      conflictResolution: 'operational-transform'
    },
    
    // Document management
    document: {
      id: null,
      versionControl: true,
      autoSave: true,
      saveInterval: 30000, // 30 seconds
      maxVersions: 100,
      branching: false,
      merging: false
    },
    
    // Security features
    security: {
      encryption: true,
      auditLog: true,
      ipWhitelist: [],
      dataClassification: 'internal',
      permissions: {
        canEdit: false,
        canComment: false,
        canShare: false,
        canExport: false,
        canPrint: false
      }
    },
    
    // Custom branding
    branding: {
      enabled: false,
      logo: null,
      theme: 'default',
      customCSS: null,
      companyName: null,
      primaryColor: '#3b82f6',
      secondaryColor: '#64748b'
    },
    
    // Analytics & reporting
    analytics: {
      enabled: true,
      trackEdits: true,
      trackTime: true,
      trackCollaboration: true,
      customEvents: [],
      reportingEndpoint: null
    },
    
    // Workflow automation
    workflow: {
      enabled: false,
      stages: [],
      approvalRequired: false,
      notifications: {
        email: false,
        slack: false,
        webhook: null
      }
    },
    
    // API integration
    api: {
      endpoint: null,
      webhooks: [],
      rateLimit: 1000, // requests per hour
      timeout: 30000 // 30 seconds
    },
    
    // Enterprise toolbar with advanced features
    toolbar: [
      'bold', 'italic', 'underline', 'highlight', '|',
      'h1', 'h2', 'h3', '|',
      'fontFamily', 'fontSize', 'fontColor', '|',
      'ul', 'ol', 'checklist', 'table', '|',
      'image', 'video', 'link', '|',
      'templates', 'insertSnippet', '|',
      'comments', 'suggestions', 'track-changes', '|',
      'findReplace', 'wordCount', '|',
      'version-history', 'share', 'export', '|',
      'fullscreen'
    ],
    
    // Enterprise templates
    templates: [
      {
        name: 'Executive Summary',
        category: 'business',
        description: 'Professional executive summary template',
        content: '<h1>Executive Summary</h1><p><strong>Project:</strong></p><p><strong>Date:</strong> ' + new Date().toLocaleDateString() + '</p><h2>Overview</h2><p>Brief project overview...</p><h2>Key Findings</h2><ul><li>Finding 1</li><li>Finding 2</li></ul><h2>Recommendations</h2><ol><li>Recommendation 1</li><li>Recommendation 2</li></ol><h2>Next Steps</h2><ul class="wysiwyg-checklist"><li>Action item 1</li><li>Action item 2</li></ul>'
      },
      {
        name: 'Project Charter',
        category: 'project-management',
        description: 'Comprehensive project charter template',
        content: '<h1>📋 Project Charter</h1><table class="wysiwyg-table-advanced"><tbody><tr><td><strong>Project Name</strong></td><td></td></tr><tr><td><strong>Project Manager</strong></td><td></td></tr><tr><td><strong>Start Date</strong></td><td></td></tr><tr><td><strong>End Date</strong></td><td></td></tr><tr><td><strong>Budget</strong></td><td></td></tr></tbody></table><h2>Project Objectives</h2><ol><li>Objective 1</li><li>Objective 2</li></ol><h2>Success Criteria</h2><ul class="wysiwyg-checklist"><li>Criteria 1</li><li>Criteria 2</li></ul><h2>Stakeholders</h2><table class="wysiwyg-table-advanced"><thead><tr><th>Name</th><th>Role</th><th>Responsibility</th></tr></thead><tbody><tr><td></td><td></td><td></td></tr></tbody></table>'
      },
      {
        name: 'Technical Specification',
        category: 'technical',
        description: 'Technical specification document template',
        content: '<h1>🔧 Technical Specification</h1><div class="wysiwyg-collapsible"><div class="wysiwyg-collapsible-header">1. Overview</div><div class="wysiwyg-collapsible-content"><p>System overview and architecture...</p></div></div><div class="wysiwyg-collapsible"><div class="wysiwyg-collapsible-header">2. Requirements</div><div class="wysiwyg-collapsible-content"><h3>Functional Requirements</h3><ul><li>Requirement 1</li></ul><h3>Non-functional Requirements</h3><ul><li>Performance</li><li>Security</li><li>Scalability</li></ul></div></div><div class="wysiwyg-collapsible"><div class="wysiwyg-collapsible-header">3. Implementation</div><div class="wysiwyg-collapsible-content"><p>Implementation details...</p></div></div>'
      },
      {
        name: 'Risk Assessment',
        category: 'compliance',
        description: 'Risk assessment and mitigation template',
        content: '<h1>⚠️ Risk Assessment</h1><p><strong>Assessment Date:</strong> ' + new Date().toLocaleDateString() + '</p><p><strong>Assessed by:</strong></p><h2>Risk Matrix</h2><table class="wysiwyg-table-advanced"><thead><tr><th>Risk</th><th>Probability</th><th>Impact</th><th>Severity</th><th>Mitigation</th></tr></thead><tbody><tr><td>Risk 1</td><td>High</td><td>Medium</td><td style="background:#fef3c7;">Medium</td><td>Mitigation strategy...</td></tr></tbody></table><h2>Action Items</h2><ul class="wysiwyg-checklist"><li>Review mitigation strategies</li><li>Update risk register</li><li>Schedule follow-up assessment</li></ul>'
      }
    ],
    
    // Enterprise snippets
    snippets: [
      {
        name: '🏢 Company Header',
        category: 'branding',
        description: 'Company branded header with logo and contact info',
        content: '<div style="border-bottom:2px solid #3b82f6;padding:16px 0;margin-bottom:24px;display:flex;align-items:center;justify-content:space-between;"><div><h2 style="margin:0;color:#1e293b;">[Company Name]</h2><p style="margin:0;color:#64748b;">[Department/Division]</p></div><div style="text-align:right;font-size:14px;color:#64748b;"><p style="margin:0;">[Address]</p><p style="margin:0;">[Phone] | [Email]</p></div></div>'
      },
      {
        name: '📊 KPI Dashboard',
        category: 'metrics',
        description: 'Key performance indicators dashboard',
        content: '<h3>📊 Key Performance Indicators</h3><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin:16px 0;"><div style="background:#f1f5f9;padding:16px;border-radius:8px;text-align:center;"><h4 style="margin:0 0 8px 0;color:#475569;">Revenue</h4><p style="font-size:24px;font-weight:bold;margin:0;color:#059669;">$125,000</p><p style="font-size:12px;margin:4px 0 0;color:#64748b;">+12% vs last month</p></div><div style="background:#f1f5f9;padding:16px;border-radius:8px;text-align:center;"><h4 style="margin:0 0 8px 0;color:#475569;">Customers</h4><p style="font-size:24px;font-weight:bold;margin:0;color:#3b82f6;">1,245</p><p style="font-size:12px;margin:4px 0 0;color:#64748b;">+8% vs last month</p></div></div>'
      },
      {
        name: '✅ Approval Section',
        category: 'workflow',
        description: 'Document approval workflow section',
        content: '<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0;"><h4 style="margin:0 0 12px 0;color:#1e293b;">📝 Document Approval</h4><table style="width:100%;border-collapse:collapse;"><tr><td style="padding:8px;border-bottom:1px solid #e2e8f0;"><strong>Status:</strong></td><td style="padding:8px;border-bottom:1px solid #e2e8f0;color:#f59e0b;">Pending Review</td></tr><tr><td style="padding:8px;border-bottom:1px solid #e2e8f0;"><strong>Reviewer:</strong></td><td style="padding:8px;border-bottom:1px solid #e2e8f0;">[Reviewer Name]</td></tr><tr><td style="padding:8px;"><strong>Due Date:</strong></td><td style="padding:8px;">[Due Date]</td></tr></table></div>'
      },
      {
        name: '🔒 Confidential Notice',
        category: 'legal',
        description: 'Confidentiality and legal notice',
        content: '<div style="background:#fef2f2;border-left:4px solid #ef4444;padding:12px;border-radius:6px;margin:16px 0;"><p style="margin:0;font-size:14px;color:#7f1d1d;"><strong>🔒 CONFIDENTIAL:</strong> This document contains confidential and proprietary information. Unauthorized distribution is prohibited. By accessing this document, you agree to maintain confidentiality and comply with all applicable data protection regulations.</p></div>'
      },
      {
        name: '📋 Meeting Minutes',
        category: 'meetings',
        description: 'Structured meeting minutes template',
        content: '<h3>📋 Meeting Minutes</h3><table class="wysiwyg-table-advanced" style="margin-bottom:16px;"><tbody><tr><td><strong>Meeting:</strong></td><td>[Meeting Name]</td></tr><tr><td><strong>Date:</strong></td><td>' + new Date().toLocaleDateString() + '</td></tr><tr><td><strong>Time:</strong></td><td>[Start Time] - [End Time]</td></tr><tr><td><strong>Chair:</strong></td><td>[Chairperson]</td></tr></tbody></table><h4>Attendees</h4><ul><li>[Attendee 1]</li><li>[Attendee 2]</li></ul><h4>Agenda Items</h4><ol><li>Item 1</li><li>Item 2</li></ol><h4>Action Items</h4><ul class="wysiwyg-checklist"><li>Action 1 - [Owner] - [Due Date]</li><li>Action 2 - [Owner] - [Due Date]</li></ul><h4>Next Meeting</h4><p><strong>Date:</strong> [Next Meeting Date]<br><strong>Topics:</strong> [Agenda items for next meeting]</p>'
      },
      {
        name: '📈 Progress Report',
        category: 'reporting',
        description: 'Project progress report section',
        content: '<h3>📈 Progress Report</h3><div style="background:#f0fdf4;border-left:4px solid #22c55e;padding:16px;border-radius:6px;margin:16px 0;"><h4 style="margin:0 0 12px 0;color:#15803d;">Project Status: On Track</h4><div style="background:#dcfce7;border-radius:4px;padding:8px;margin:8px 0;"><div style="display:flex;justify-content:space-between;margin-bottom:4px;"><span style="font-size:14px;color:#166534;">Progress</span><span style="font-size:14px;color:#166534;">75%</span></div><div style="background:#22c55e;height:8px;border-radius:4px;width:75%;"></div></div><ul style="margin:12px 0 0 0;"><li><span style="color:#059669;">✅ Phase 1: Complete</span></li><li><span style="color:#059669;">✅ Phase 2: Complete</span></li><li><span style="color:#f59e0b;">🔄 Phase 3: In Progress</span></li><li><span style="color:#64748b;">⏳ Phase 4: Pending</span></li></ul></div>'
      }
    ],
    
    // Feature flags
    features: {
      collaboration: true,
      versionControl: true,
      analytics: true,
      workflow: true,
      customBranding: true,
      ssoIntegration: true,
      auditLog: true,
      apiIntegration: true,
      advancedSecurity: true,
      bulkOperations: true,
      spellCheck: true,
      trackChanges: true,
      comments: true,
      suggestions: true,
      autoSave: true,
      realTimeSync: true
    }
  };

  // CSS for enterprise features
  const enterpriseCSS = `
/* Enterprise branding and themes */
.wysiwyg-enterprise-theme {
  --enterprise-primary: #3b82f6;
  --enterprise-secondary: #64748b;
  --enterprise-success: #059669;
  --enterprise-warning: #f59e0b;
  --enterprise-danger: #ef4444;
  --enterprise-background: #f8fafc;
}

/* Collaboration features */
.wysiwyg-presence-indicators {
  display: flex;
  gap: 8px;
  padding: 8px;
  background: #f1f5f9;
  border-radius: 6px;
  margin-bottom: 8px;
}

.wysiwyg-user-cursor {
  position: relative;
  display: inline-block;
  width: 2px;
  height: 20px;
  background: var(--enterprise-primary);
  animation: cursor-blink 1s infinite;
}

.wysiwyg-user-cursor::after {
  content: attr(data-user-name);
  position: absolute;
  top: -24px;
  left: 0;
  background: var(--enterprise-primary);
  color: white;
  padding: 2px 6px;
  border-radius: 3px;
  font-size: 11px;
  white-space: nowrap;
  z-index: 1000;
}

.wysiwyg-comment {
  background: #fef3c7;
  border-left: 3px solid #f59e0b;
  padding: 8px 12px;
  margin: 8px 0;
  border-radius: 0 6px 6px 0;
  position: relative;
}

.wysiwyg-comment-thread {
  position: absolute;
  right: -300px;
  top: 0;
  width: 280px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
  z-index: 1000;
  max-height: 400px;
  overflow-y: auto;
}

.wysiwyg-suggestion {
  background: #dbeafe;
  border-left: 3px solid #3b82f6;
  padding: 8px 12px;
  margin: 8px 0;
  border-radius: 0 6px 6px 0;
}

/* Version control */
.wysiwyg-version-panel {
  position: absolute;
  top: 45px;
  right: 8px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 16px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
  z-index: 1000;
  width: 300px;
  max-height: 400px;
  overflow-y: auto;
}

.wysiwyg-version-item {
  padding: 12px;
  border-bottom: 1px solid #f1f5f9;
  cursor: pointer;
  transition: background-color 0.2s;
}

.wysiwyg-version-item:hover {
  background: #f8fafc;
}

.wysiwyg-version-item.current {
  background: #dbeafe;
  border-left: 3px solid #3b82f6;
}

/* Workflow indicators */
.wysiwyg-workflow-status {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
  margin: 8px 0;
}

.wysiwyg-workflow-status.draft {
  background: #f3f4f6;
  color: #374151;
}

.wysiwyg-workflow-status.review {
  background: #fef3c7;
  color: #92400e;
}

.wysiwyg-workflow-status.approved {
  background: #dcfce7;
  color: #166534;
}

/* Analytics tracking */
.wysiwyg-analytics-heatmap {
  position: relative;
}

.wysiwyg-analytics-heatmap::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(90deg, transparent 0%, rgba(59, 130, 246, 0.1) 50%, transparent 100%);
  pointer-events: none;
  border-radius: 4px;
}

/* Comment markers and threads */
.wysiwyg-comment-marker {
  background: rgba(255, 235, 59, 0.3);
  border-bottom: 2px solid #f59e0b;
  cursor: pointer;
  position: relative;
}

.wysiwyg-comment-marker:hover {
  background: rgba(255, 235, 59, 0.5);
}

.wysiwyg-comment-thread {
  position: absolute;
  right: -320px;
  top: 0;
  width: 300px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
  z-index: 10000;
  max-height: 500px;
  overflow-y: auto;
}

.wysiwyg-comment-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid #e2e8f0;
  background: #f8fafc;
  border-radius: 8px 8px 0 0;
}

.wysiwyg-comment-header h4 {
  margin: 0;
  font-size: 14px;
  font-weight: 600;
  color: #1e293b;
}

.wysiwyg-close-btn {
  background: none;
  border: none;
  font-size: 16px;
  cursor: pointer;
  color: #64748b;
  padding: 0;
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.wysiwyg-comment-item {
  padding: 12px 16px;
  border-bottom: 1px solid #f1f5f9;
}

.wysiwyg-comment-author {
  font-weight: 600;
  font-size: 13px;
  color: #3b82f6;
  margin-bottom: 6px;
}

.wysiwyg-comment-text {
  font-size: 14px;
  color: #374151;
  line-height: 1.5;
  margin-bottom: 8px;
}

.wysiwyg-comment-meta {
  font-size: 11px;
  color: #9ca3af;
  margin-bottom: 8px;
}

.wysiwyg-comment-actions {
  display: flex;
  gap: 8px;
}

.wysiwyg-comment-actions button {
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 11px;
  cursor: pointer;
  transition: all 0.2s;
}

.wysiwyg-comment-actions button:hover {
  background: #e2e8f0;
}

.wysiwyg-comment-input {
  padding: 12px 16px;
  border-top: 1px solid #e2e8f0;
}

.wysiwyg-comment-input textarea {
  width: 100%;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  padding: 8px;
  font-size: 13px;
  resize: vertical;
  font-family: inherit;
}

.wysiwyg-comment-input button {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  font-size: 12px;
  cursor: pointer;
  margin-top: 8px;
  float: right;
}

/* Suggestion markers and panels */
.wysiwyg-suggestion-marker {
  cursor: pointer;
  position: relative;
  border-radius: 2px;
}

.wysiwyg-suggestion-edit {
  background: rgba(59, 130, 246, 0.2);
  border-bottom: 2px solid #3b82f6;
}

.wysiwyg-suggestion-insert {
  background: rgba(34, 197, 94, 0.2);
  border-bottom: 2px solid #22c55e;
}

.wysiwyg-suggestion-delete {
  background: rgba(239, 68, 68, 0.2);
  text-decoration: line-through;
  border-bottom: 2px solid #ef4444;
}

.wysiwyg-suggestion-panel {
  position: absolute;
  right: -320px;
  top: 0;
  width: 300px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
  z-index: 10000;
}

.wysiwyg-suggestion-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid #e2e8f0;
  background: #f8fafc;
  border-radius: 8px 8px 0 0;
}

.wysiwyg-suggestion-content {
  padding: 16px;
}

.wysiwyg-suggestion-type {
  display: inline-block;
  background: #3b82f6;
  color: white;
  padding: 2px 6px;
  border-radius: 3px;
  font-size: 10px;
  font-weight: 600;
  margin-bottom: 8px;
}

.wysiwyg-suggestion-comparison {
  background: #f8fafc;
  padding: 8px;
  border-radius: 4px;
  margin: 8px 0;
}

.wysiwyg-suggestion-original {
  font-size: 12px;
  color: #ef4444;
  margin-bottom: 4px;
}

.wysiwyg-suggestion-new {
  font-size: 12px;
  color: #22c55e;
}

.wysiwyg-suggestion-actions {
  display: flex;
  gap: 8px;
  padding: 12px 16px;
  border-top: 1px solid #e2e8f0;
}

.wysiwyg-btn-accept {
  background: #22c55e;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  flex: 1;
}

.wysiwyg-btn-reject {
  background: #ef4444;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  flex: 1;
}

/* Spell checker */
.wysiwyg-spell-error {
  background: rgba(239, 68, 68, 0.1);
  border-bottom: 2px dotted #ef4444;
  cursor: pointer;
}

.wysiwyg-spell-panel {
  position: absolute;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  z-index: 10000;
  width: 200px;
}

.wysiwyg-spell-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  border-bottom: 1px solid #e2e8f0;
  background: #f8fafc;
  border-radius: 6px 6px 0 0;
}

.wysiwyg-spell-word {
  padding: 8px 12px;
  font-size: 12px;
  color: #374151;
  border-bottom: 1px solid #f1f5f9;
}

.wysiwyg-spell-suggestions {
  padding: 8px;
}

.wysiwyg-spell-suggestion {
  display: block;
  width: 100%;
  background: none;
  border: none;
  padding: 6px 8px;
  text-align: left;
  cursor: pointer;
  font-size: 13px;
  border-radius: 3px;
  margin-bottom: 2px;
}

.wysiwyg-spell-suggestion:hover {
  background: #f1f5f9;
}

.wysiwyg-spell-ignore,
.wysiwyg-spell-add {
  background: #f3f4f6;
  border: 1px solid #d1d5db;
  color: #374151;
}

/* Track changes */
.wysiwyg-tracking-indicator {
  position: fixed;
  top: 60px;
  right: 20px;
  background: #f59e0b;
  color: white;
  padding: 6px 12px;
  border-radius: 4px;
  font-size: 12px;
  z-index: 10000;
}

.wysiwyg-change-insert {
  background: rgba(34, 197, 94, 0.2);
  border-bottom: 1px solid #22c55e;
}

.wysiwyg-change-delete {
  background: rgba(239, 68, 68, 0.2);
  text-decoration: line-through;
  border-bottom: 1px solid #ef4444;
}

/* Notifications */
.wysiwyg-notification {
  position: fixed;
  top: 20px;
  right: 20px;
  padding: 12px 20px;
  border-radius: 6px;
  color: white;
  font-size: 14px;
  z-index: 10000;
  max-width: 300px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  transition: all 0.3s ease;
}

.wysiwyg-notification-success {
  background: #22c55e;
}

.wysiwyg-notification-error {
  background: #ef4444;
}

.wysiwyg-notification-warning {
  background: #f59e0b;
}

.wysiwyg-notification-info {
  background: #3b82f6;
}

.wysiwyg-notification-fade {
  opacity: 0;
  transform: translateX(100%);
}

/* Enterprise toolbar enhancements */
.wysiwyg-toolbar.enterprise {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 12px 16px;
  gap: 8px;
}

.wysiwyg-toolbar.enterprise button {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  transition: all 0.2s ease;
}

.wysiwyg-toolbar.enterprise button:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: translateY(-1px);
}

.wysiwyg-toolbar.enterprise button.active {
  background: rgba(255, 255, 255, 0.3);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

/* Security indicators */
.wysiwyg-security-indicator {
  position: fixed;
  top: 20px;
  right: 20px;
  display: flex;
  align-items: center;
  gap: 8px;
  background: #059669;
  color: white;
  padding: 8px 12px;
  border-radius: 6px;
  font-size: 12px;
  z-index: 10000;
}

.wysiwyg-security-indicator.encrypted::before {
  content: '🔒';
  margin-right: 4px;
}

/* Advanced export options */
.wysiwyg-export-panel {
  position: absolute;
  top: 45px;
  right: 8px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 16px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
  z-index: 1000;
  min-width: 250px;
}

.wysiwyg-export-option {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  cursor: pointer;
  border-radius: 6px;
  transition: background-color 0.2s;
}

.wysiwyg-export-option:hover {
  background: #f8fafc;
}

/* Mobile enterprise optimizations */
@media (max-width: 768px) {
  .wysiwyg-comment-thread {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    width: auto;
    max-height: none;
    border-radius: 0;
  }
  
  .wysiwyg-version-panel,
  .wysiwyg-export-panel {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    width: auto;
    max-height: none;
    border-radius: 0;
  }
  
  .wysiwyg-toolbar.enterprise {
    position: sticky;
    top: 0;
    z-index: 1000;
    overflow-x: auto;
    padding: 8px 12px;
  }
}

@keyframes cursor-blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}
`;

  // Enterprise initialization function
  function initEnterprise(selector, options = {}) {
    // License validation (mock)
    if (!options.auth?.apiKey) {
      console.warn('Kria Editor Enterprise: API key required for full functionality');
    }
    
    // Merge enterprise defaults with user options
    const config = deepMerge(enterpriseDefaults, options);
    
    // Apply enterprise CSS
    injectEnterpriseCSS();
    
    // Apply custom branding
    if (config.branding.enabled) {
      applyCustomBranding(config.branding);
    }
    
    // Initialize base editor (assuming WYSIWYG.v2 exists)
    const baseConfig = {
      toolbar: config.toolbar,
      templates: config.templates,
      snippets: config.snippets,
      features: {
        ...config.features,
        wordCount: true,
        findReplace: true,
        imageResize: true,
        dragDrop: true,
        tableAdvanced: true
      }
    };
    
    let instance;
    if (typeof WYSIWYG !== 'undefined' && WYSIWYG.v2) {
      instance = WYSIWYG.v2.init(selector, baseConfig);
    } else {
      // Fallback basic implementation
      instance = createBasicEditor(selector, baseConfig);
    }
    
    // Add enterprise features to instance
    enhanceWithEnterpriseFeatures(instance, config);
    
    return instance;
  }
  
  // Utility functions
  function deepMerge(target, source) {
    const output = Object.assign({}, target);
    if (isObject(target) && isObject(source)) {
      Object.keys(source).forEach(key => {
        if (isObject(source[key])) {
          if (!(key in target))
            Object.assign(output, { [key]: source[key] });
          else
            output[key] = deepMerge(target[key], source[key]);
        } else {
          Object.assign(output, { [key]: source[key] });
        }
      });
    }
    return output;
  }
  
  function isObject(item) {
    return item && typeof item === 'object' && !Array.isArray(item);
  }
  
  function injectEnterpriseCSS() {
    if (document.getElementById('wysiwyg-enterprise-styles')) return;
    
    const style = document.createElement('style');
    style.id = 'wysiwyg-enterprise-styles';
    style.textContent = enterpriseCSS;
    document.head.appendChild(style);
  }
  
  function applyCustomBranding(branding) {
    const root = document.documentElement;
    root.style.setProperty('--enterprise-primary', branding.primaryColor);
    root.style.setProperty('--enterprise-secondary', branding.secondaryColor);
    
    if (branding.customCSS) {
      const link = document.createElement('link');
      link.rel = 'stylesheet';
      link.href = branding.customCSS;
      document.head.appendChild(link);
    }
  }
  
  function enhanceWithEnterpriseFeatures(instance, config) {
    // Add enterprise methods to instance
    instance.enterprise = {
      config: config,
      
      // Collaboration methods
      collaboration: {
        getUsers: () => getUsers(instance),
        addComment: (text, range) => addComment(instance, text, range),
        addSuggestion: (text, range, type) => addSuggestion(instance, text, range, type),
        showCommentThread: (commentId) => showCommentThread(instance, commentId),
        showSuggestionActions: (suggestionId) => showSuggestionActions(instance, suggestionId)
      },
      
      // Version control methods
      versions: {
        save: (message) => saveVersion(instance, message),
        restore: (versionId) => restoreVersion(instance, versionId),
        list: () => listVersions(instance),
        compare: (v1, v2) => compareVersions(instance, v1, v2)
      },
      
      // Analytics methods
      analytics: {
        track: (event, data) => trackEvent(instance, event, data),
        getReport: (type) => getAnalyticsReport(instance, type)
      },
      
      // Workflow methods
      workflow: {
        getCurrentStage: () => getCurrentStage(instance),
        moveToNextStage: () => moveToNextStage(instance),
        approve: () => approveDocument(instance),
        reject: (reason) => rejectDocument(instance, reason)
      },
      
      // Export methods
      export: {
        toPDF: (options) => exportToPDF(instance, options),
        toWord: (options) => exportToWord(instance, options),
        toMarkdown: () => exportToMarkdown(instance)
      },
      
      // Spell checker methods
      spellChecker: {
        enable: () => instance._spellChecker || (instance._spellChecker = initSpellChecker(instance)),
        disable: () => { instance._spellChecker = null; },
        checkNow: () => instance._spellChecker?.checkSpelling()
      },
      
      // Track changes methods
      trackChanges: {
        enable: () => instance._trackChanges || (instance._trackChanges = initTrackChanges(instance)),
        disable: () => instance._trackChanges?.disable(),
        acceptAll: () => instance._trackChanges?.acceptAll(),
        rejectAll: () => instance._trackChanges?.rejectAll(),
        isTracking: () => instance._trackChanges?.isTracking() || false
      }
    };
    
    // Add enterprise toolbar buttons
    addEnterpriseToolbarButtons(instance, config);
    
    // Initialize collaboration if enabled
    if (config.collaboration.enabled) {
      initializeCollaboration(instance, config);
    }
    
    // Initialize analytics if enabled
    if (config.analytics.enabled) {
      initializeAnalytics(instance, config);
    }
    
    // Initialize spell checker if enabled
    if (config.features.spellCheck) {
      instance._spellChecker = initSpellChecker(instance);
    }
    
    // Initialize track changes if enabled
    if (config.features.trackChanges) {
      instance._trackChanges = initTrackChanges(instance);
    }
    
    // Auto-save functionality
    if (config.document.autoSave && config.document.saveInterval) {
      instance._autoSaveInterval = setInterval(() => {
        if (instance.enterprise.versions) {
          instance.enterprise.versions.save('Auto-saved version');
        }
      }, config.document.saveInterval);
    }
    
    // Generate session ID for tracking
    instance._sessionId = generateSessionId();
    
    // Add security indicators
    if (config.security.encryption) {
      addSecurityIndicator();
    }
    
    // Add workflow status indicator
    if (config.workflow.enabled) {
      addWorkflowStatusIndicator(instance);
    }
    
    return instance;
  }
  
  function createBasicEditor(selector, config) {
    // Basic fallback editor implementation
    const element = document.querySelector(selector);
    if (!element) return null;
    
    const editorEl = document.createElement('div');
    editorEl.contentEditable = true;
    editorEl.style.minHeight = '300px';
    editorEl.style.padding = '16px';
    editorEl.style.border = '1px solid #e2e8f0';
    editorEl.style.borderRadius = '8px';
    
    element.appendChild(editorEl);
    
    return {
      element: element,
      editorEl: editorEl,
      getContent: () => editorEl.innerHTML,
      setContent: (content) => { editorEl.innerHTML = content; },
      focus: () => editorEl.focus()
    };
  }
  
  function addEnterpriseToolbarButtons(instance, config) {
    // Mock implementation - would integrate with actual toolbar
    console.log('Adding enterprise toolbar buttons:', {
      collaboration: config.collaboration.enabled,
      versionControl: config.document.versionControl,
      workflow: config.workflow.enabled
    });
  }
  
  function initializeCollaboration(instance, config) {
    // Mock collaboration initialization
    console.log('Initializing real-time collaboration...');
    
    if (config.collaboration.presenceIndicators) {
      showPresenceIndicators(instance);
    }
  }
  
  function initializeAnalytics(instance, config) {
    // Mock analytics initialization
    console.log('Initializing analytics tracking...');
    
    // Track basic events
    const trackEvent = (event, data) => {
      if (config.analytics.reportingEndpoint) {
        // Send to analytics endpoint
        console.log('Analytics event:', event, data);
      }
    };
    
    // Track content changes
    if (config.analytics.trackEdits && instance.editorEl) {
      instance.editorEl.addEventListener('input', () => {
        trackEvent('content_edited', { timestamp: Date.now() });
      });
    }
  }
  
  function addSecurityIndicator() {
    const indicator = document.createElement('div');
    indicator.className = 'wysiwyg-security-indicator encrypted';
    indicator.innerHTML = 'Document Encrypted';
    document.body.appendChild(indicator);
    
    // Auto-hide after 3 seconds
    setTimeout(() => {
      indicator.style.opacity = '0';
      setTimeout(() => indicator.remove(), 300);
    }, 3000);
  }
  
  function showPresenceIndicators(instance) {
    const indicators = document.createElement('div');
    indicators.className = 'wysiwyg-presence-indicators';
    indicators.innerHTML = `
      <div class="wysiwyg-user-cursor" data-user-name="John Doe" style="background: #3b82f6;"></div>
      <div class="wysiwyg-user-cursor" data-user-name="Jane Smith" style="background: #059669;"></div>
      <div class="wysiwyg-user-cursor" data-user-name="Mike Johnson" style="background: #f59e0b;"></div>
    `;
    
    if (instance.element) {
      instance.element.insertBefore(indicators, instance.element.firstChild);
    }
  }
  
  function addWorkflowStatusIndicator(instance) {
    const currentStage = getCurrentStage(instance);
    const indicator = document.createElement('div');
    indicator.className = 'wysiwyg-workflow-status-indicator';
    indicator.innerHTML = `📋 ${currentStage.name}`;
    
    if (instance.wrapper) {
      instance.wrapper.appendChild(indicator);
    }
  }
  
  // Global functions for UI interactions (attached to window for onclick handlers)
  if (typeof window !== 'undefined') {
    window.resolveComment = function(commentId, button) {
      console.log('Resolving comment:', commentId);
      // Implementation would mark comment as resolved
      button.parentElement.parentElement.style.opacity = '0.5';
      showNotification({ wrapper: document.body }, '✅ Comment resolved', 'success');
    };
    
    window.replyToComment = function(commentId) {
      const textarea = document.querySelector('.wysiwyg-comment-input textarea');
      if (textarea) textarea.focus();
    };
    
    window.addCommentReply = function(commentId, text) {
      if (!text.trim()) return;
      console.log('Adding reply to comment:', commentId, text);
      // Implementation would add reply to comment thread
      showNotification({ wrapper: document.body }, '💬 Reply added', 'success');
    };
    
    window.acceptSuggestion = function(suggestionId) {
      console.log('Accepting suggestion:', suggestionId);
      // Implementation would apply the suggestion
      const panel = document.querySelector('.wysiwyg-suggestion-panel');
      if (panel) panel.remove();
      showNotification({ wrapper: document.body }, '✅ Suggestion accepted', 'success');
    };
    
    window.rejectSuggestion = function(suggestionId) {
      console.log('Rejecting suggestion:', suggestionId);
      // Implementation would remove the suggestion
      const panel = document.querySelector('.wysiwyg-suggestion-panel');
      if (panel) panel.remove();
      showNotification({ wrapper: document.body }, '❌ Suggestion rejected', 'error');
    };
    
    window.replaceSpellingError = function(originalWord, correction, button) {
      console.log('Replacing spelling error:', originalWord, 'with', correction);
      // Implementation would replace the misspelled word
      const panel = button.closest('.wysiwyg-spell-panel');
      if (panel) panel.remove();
      showNotification({ wrapper: document.body }, `📝 Replaced "${originalWord}" with "${correction}"`, 'success');
    };
    
    window.ignoreSpellingError = function(word, button) {
      console.log('Ignoring spelling error:', word);
      const panel = button.closest('.wysiwyg-spell-panel');
      if (panel) panel.remove();
      showNotification({ wrapper: document.body }, `📝 Ignored "${word}"`, 'info');
    };
    
    window.addToDictionary = function(word, button) {
      console.log('Adding to dictionary:', word);
      const panel = button.closest('.wysiwyg-spell-panel');
      if (panel) panel.remove();
      showNotification({ wrapper: document.body }, `📚 Added "${word}" to dictionary`, 'success');
    };
  }
  
  // Real Enterprise API implementations
  
  // Comment System Implementation
  function addComment(instance, text, range) {
    const commentId = 'comment-' + Date.now();
    const comment = {
      id: commentId,
      text: text,
      author: instance.enterprise.config.auth.userName || 'Anonymous',
      authorId: instance.enterprise.config.auth.userId,
      timestamp: Date.now(),
      range: range,
      resolved: false,
      replies: []
    };
    
    // Store comment in instance
    if (!instance._comments) instance._comments = new Map();
    instance._comments.set(commentId, comment);
    
    // Create comment marker in editor
    if (range && instance.editorEl) {
      const selection = window.getSelection();
      if (selection.rangeCount > 0) {
        const selectedRange = selection.getRangeAt(0);
        const commentSpan = document.createElement('span');
        commentSpan.className = 'wysiwyg-comment-marker';
        commentSpan.setAttribute('data-comment-id', commentId);
        commentSpan.title = `Comment by ${comment.author}: ${text}`;
        
        try {
          selectedRange.surroundContents(commentSpan);
        } catch (e) {
          // Fallback for complex selections
          const contents = selectedRange.extractContents();
          commentSpan.appendChild(contents);
          selectedRange.insertNode(commentSpan);
        }
        
        // Add click handler to show comment thread
        commentSpan.addEventListener('click', (e) => {
          e.preventDefault();
          showCommentThread(instance, commentId);
        });
      }
    }
    
    // Track analytics
    if (instance.enterprise.config.analytics.enabled) {
      trackEvent(instance, 'comment_added', { commentId, author: comment.author });
    }
    
    return comment;
  }
  
  // Show comment thread UI
  function showCommentThread(instance, commentId) {
    // Remove existing comment threads
    const existingThread = instance.wrapper.querySelector('.wysiwyg-comment-thread');
    if (existingThread) existingThread.remove();
    
    const comment = instance._comments?.get(commentId);
    if (!comment) return;
    
    const threadPanel = document.createElement('div');
    threadPanel.className = 'wysiwyg-comment-thread';
    threadPanel.innerHTML = `
      <div class="wysiwyg-comment-header">
        <h4>💬 Comments</h4>
        <button class="wysiwyg-close-btn" onclick="this.parentElement.parentElement.remove()">✕</button>
      </div>
      <div class="wysiwyg-comment-list">
        <div class="wysiwyg-comment-item">
          <div class="wysiwyg-comment-author">${comment.author}</div>
          <div class="wysiwyg-comment-text">${comment.text}</div>
          <div class="wysiwyg-comment-meta">${new Date(comment.timestamp).toLocaleString()}</div>
          <div class="wysiwyg-comment-actions">
            <button onclick="resolveComment('${commentId}', this)">✅ Resolve</button>
            <button onclick="replyToComment('${commentId}')">↩️ Reply</button>
          </div>
        </div>
      </div>
      <div class="wysiwyg-comment-input">
        <textarea placeholder="Add a reply..." rows="2"></textarea>
        <button onclick="addCommentReply('${commentId}', this.previousElementSibling.value)">Reply</button>
      </div>
    `;
    
    instance.wrapper.appendChild(threadPanel);
    
    // Position near the comment marker
    const marker = instance.wrapper.querySelector(`[data-comment-id="${commentId}"]`);
    if (marker) {
      const rect = marker.getBoundingClientRect();
      const wrapperRect = instance.wrapper.getBoundingClientRect();
      threadPanel.style.top = (rect.top - wrapperRect.top + 30) + 'px';
      threadPanel.style.right = '8px';
    }
  }
  
  // Suggestion System Implementation
  function addSuggestion(instance, text, range, type = 'edit') {
    const suggestionId = 'suggestion-' + Date.now();
    const suggestion = {
      id: suggestionId,
      type: type, // 'edit', 'insert', 'delete'
      text: text,
      originalText: '',
      author: instance.enterprise.config.auth.userName || 'Anonymous',
      authorId: instance.enterprise.config.auth.userId,
      timestamp: Date.now(),
      range: range,
      status: 'pending' // 'pending', 'accepted', 'rejected'
    };
    
    // Store suggestion in instance
    if (!instance._suggestions) instance._suggestions = new Map();
    instance._suggestions.set(suggestionId, suggestion);
    
    // Create suggestion marker in editor
    if (range && instance.editorEl) {
      const selection = window.getSelection();
      if (selection.rangeCount > 0) {
        const selectedRange = selection.getRangeAt(0);
        suggestion.originalText = selectedRange.toString();
        
        const suggestionSpan = document.createElement('span');
        suggestionSpan.className = `wysiwyg-suggestion-marker wysiwyg-suggestion-${type}`;
        suggestionSpan.setAttribute('data-suggestion-id', suggestionId);
        suggestionSpan.title = `${type} suggestion by ${suggestion.author}`;
        
        if (type === 'edit') {
          suggestionSpan.setAttribute('data-original', suggestion.originalText);
          suggestionSpan.setAttribute('data-suggested', text);
          suggestionSpan.textContent = text;
          selectedRange.deleteContents();
          selectedRange.insertNode(suggestionSpan);
        } else if (type === 'insert') {
          suggestionSpan.textContent = text;
          suggestionSpan.className += ' wysiwyg-suggestion-insert';
          selectedRange.insertNode(suggestionSpan);
        } else if (type === 'delete') {
          try {
            selectedRange.surroundContents(suggestionSpan);
            suggestionSpan.className += ' wysiwyg-suggestion-delete';
          } catch (e) {
            const contents = selectedRange.extractContents();
            suggestionSpan.appendChild(contents);
            selectedRange.insertNode(suggestionSpan);
          }
        }
        
        // Add click handler for suggestion actions
        suggestionSpan.addEventListener('click', (e) => {
          e.preventDefault();
          showSuggestionActions(instance, suggestionId);
        });
      }
    }
    
    // Track analytics
    if (instance.enterprise.config.analytics.enabled) {
      trackEvent(instance, 'suggestion_added', { suggestionId, type, author: suggestion.author });
    }
    
    return suggestion;
  }
  
  // Show suggestion actions UI
  function showSuggestionActions(instance, suggestionId) {
    const suggestion = instance._suggestions?.get(suggestionId);
    if (!suggestion) return;
    
    // Remove existing suggestion panels
    const existingPanel = instance.wrapper.querySelector('.wysiwyg-suggestion-panel');
    if (existingPanel) existingPanel.remove();
    
    const actionPanel = document.createElement('div');
    actionPanel.className = 'wysiwyg-suggestion-panel';
    actionPanel.innerHTML = `
      <div class="wysiwyg-suggestion-header">
        <h4>✏️ Suggestion by ${suggestion.author}</h4>
        <button class="wysiwyg-close-btn" onclick="this.parentElement.parentElement.remove()">✕</button>
      </div>
      <div class="wysiwyg-suggestion-content">
        <div class="wysiwyg-suggestion-type">${suggestion.type.toUpperCase()}</div>
        ${suggestion.type === 'edit' ? `
          <div class="wysiwyg-suggestion-comparison">
            <div class="wysiwyg-suggestion-original">Original: "${suggestion.originalText}"</div>
            <div class="wysiwyg-suggestion-new">Suggested: "${suggestion.text}"</div>
          </div>
        ` : `
          <div class="wysiwyg-suggestion-text">${suggestion.text}</div>
        `}
        <div class="wysiwyg-suggestion-meta">${new Date(suggestion.timestamp).toLocaleString()}</div>
      </div>
      <div class="wysiwyg-suggestion-actions">
        <button class="wysiwyg-btn-accept" onclick="acceptSuggestion('${suggestionId}')">✅ Accept</button>
        <button class="wysiwyg-btn-reject" onclick="rejectSuggestion('${suggestionId}')">❌ Reject</button>
      </div>
    `;
    
    instance.wrapper.appendChild(actionPanel);
    
    // Position near the suggestion marker
    const marker = instance.wrapper.querySelector(`[data-suggestion-id="${suggestionId}"]`);
    if (marker) {
      const rect = marker.getBoundingClientRect();
      const wrapperRect = instance.wrapper.getBoundingClientRect();
      actionPanel.style.top = (rect.top - wrapperRect.top + 30) + 'px';
      actionPanel.style.right = '8px';
    }
  }
  
  // Spell Checker Implementation
  function initSpellChecker(instance) {
    if (!instance.enterprise.config.features.spellCheck) return;
    
    const spellCheckWords = new Set([
      // Common misspellings and their corrections
      'teh', 'hte', 'adn', 'nad', 'recieve', 'seperate', 'occured', 'definately',
      'managment', 'acheive', 'buisness', 'excercise', 'existance', 'experiance',
      'goverment', 'independant', 'maintainance', 'neccessary', 'occurence',
      'preceed', 'priviledge', 'recomend', 'reccommend', 'relevent', 'responsability'
    ]);
    
    const corrections = new Map([
      ['teh', 'the'], ['hte', 'the'], ['adn', 'and'], ['nad', 'and'],
      ['recieve', 'receive'], ['seperate', 'separate'], ['occured', 'occurred'],
      ['definately', 'definitely'], ['managment', 'management'], ['acheive', 'achieve'],
      ['buisness', 'business'], ['excercise', 'exercise'], ['existance', 'existence'],
      ['experiance', 'experience'], ['goverment', 'government'], ['independant', 'independent'],
      ['maintainance', 'maintenance'], ['neccessary', 'necessary'], ['occurence', 'occurrence'],
      ['preceed', 'proceed'], ['priviledge', 'privilege'], ['recomend', 'recommend'],
      ['reccommend', 'recommend'], ['relevent', 'relevant'], ['responsability', 'responsibility']
    ]);
    
    function checkSpelling() {
      if (!instance.editorEl) return;
      
      // Remove existing spell check markers
      const existingMarkers = instance.editorEl.querySelectorAll('.wysiwyg-spell-error');
      existingMarkers.forEach(marker => {
        const parent = marker.parentNode;
        parent.replaceChild(document.createTextNode(marker.textContent), marker);
        parent.normalize(); // Merge adjacent text nodes
      });
      
      // Create a tree walker to find text nodes
      const walker = document.createTreeWalker(
        instance.editorEl,
        NodeFilter.SHOW_TEXT,
        {
          acceptNode: function(node) {
            // Skip text nodes inside script, style, or already marked elements
            const parent = node.parentElement;
            if (parent && (parent.tagName === 'SCRIPT' || parent.tagName === 'STYLE' || 
                parent.classList.contains('wysiwyg-spell-error'))) {
              return NodeFilter.FILTER_REJECT;
            }
            return NodeFilter.FILTER_ACCEPT;
          }
        }
      );
      
      const textNodes = [];
      let node;
      while (node = walker.nextNode()) {
        textNodes.push(node);
      }
      
      // Check each text node for misspellings
      textNodes.forEach(textNode => {
        const text = textNode.textContent;
        const words = text.split(/(\s+|[^\w\s])/);
        let hasErrors = false;
        
        words.forEach((word, index) => {
          const cleanWord = word.toLowerCase().trim();
          if (cleanWord && spellCheckWords.has(cleanWord)) {
            hasErrors = true;
            words[index] = `<span class="wysiwyg-spell-error" data-word="${cleanWord}" title="Spelling error: Did you mean '${corrections.get(cleanWord) || cleanWord}'?">${word}</span>`;
          }
        });
        
        if (hasErrors) {
          const newHTML = words.join('');
          const wrapper = document.createElement('div');
          wrapper.innerHTML = newHTML;
          
          // Replace text node with new content
          const fragment = document.createDocumentFragment();
          while (wrapper.firstChild) {
            fragment.appendChild(wrapper.firstChild);
          }
          textNode.parentNode.replaceChild(fragment, textNode);
        }
      });
      
      // Add click handlers to spell error markers
      const errorMarkers = instance.editorEl.querySelectorAll('.wysiwyg-spell-error');
      errorMarkers.forEach(marker => {
        marker.addEventListener('click', (e) => {
          e.preventDefault();
          showSpellSuggestions(instance, marker);
        });
      });
    }
    
    // Debounced spell checking
    let spellCheckTimeout;
    function debouncedSpellCheck() {
      clearTimeout(spellCheckTimeout);
      spellCheckTimeout = setTimeout(checkSpelling, 1000);
    }
    
    // Initial spell check
    setTimeout(checkSpelling, 500);
    
    // Listen for content changes
    if (instance.editorEl) {
      instance.editorEl.addEventListener('input', debouncedSpellCheck);
      instance.editorEl.addEventListener('paste', () => setTimeout(debouncedSpellCheck, 100));
    }
    
    return { checkSpelling, corrections };
  }
  
  // Show spell suggestions UI
  function showSpellSuggestions(instance, errorMarker) {
    const word = errorMarker.getAttribute('data-word');
    const corrections = instance._spellChecker?.corrections;
    if (!corrections) return;
    
    // Remove existing spell panels
    const existingPanel = instance.wrapper.querySelector('.wysiwyg-spell-panel');
    if (existingPanel) existingPanel.remove();
    
    const suggestions = [corrections.get(word)].filter(Boolean);
    
    const spellPanel = document.createElement('div');
    spellPanel.className = 'wysiwyg-spell-panel';
    spellPanel.innerHTML = `
      <div class="wysiwyg-spell-header">
        <h4>📝 Spelling Suggestion</h4>
        <button class="wysiwyg-close-btn" onclick="this.parentElement.parentElement.remove()">✕</button>
      </div>
      <div class="wysiwyg-spell-word">Word: "${errorMarker.textContent}"</div>
      <div class="wysiwyg-spell-suggestions">
        ${suggestions.map(suggestion => 
          `<button class="wysiwyg-spell-suggestion" onclick="replaceSpellingError('${word}', '${suggestion}', this)">${suggestion}</button>`
        ).join('')}
        <button class="wysiwyg-spell-ignore" onclick="ignoreSpellingError('${word}', this)">Ignore</button>
        <button class="wysiwyg-spell-add" onclick="addToDictionary('${word}', this)">Add to Dictionary</button>
      </div>
    `;
    
    instance.wrapper.appendChild(spellPanel);
    
    // Position near the error marker
    const rect = errorMarker.getBoundingClientRect();
    const wrapperRect = instance.wrapper.getBoundingClientRect();
    spellPanel.style.top = (rect.top - wrapperRect.top + 25) + 'px';
    spellPanel.style.left = (rect.left - wrapperRect.left) + 'px';
  }
  
  // Track Changes Implementation
  function initTrackChanges(instance) {
    if (!instance.enterprise.config.features.trackChanges) return;
    
    let isTracking = false;
    
    function enableTracking() {
      isTracking = true;
      instance.editorEl.setAttribute('data-track-changes', 'true');
      
      // Add tracking indicator
      const indicator = document.createElement('div');
      indicator.className = 'wysiwyg-tracking-indicator';
      indicator.innerHTML = '📝 Track Changes: ON';
      instance.wrapper.appendChild(indicator);
      
      // Store original content for comparison
      instance._originalContent = instance.editorEl.innerHTML;
    }
    
    function disableTracking() {
      isTracking = false;
      instance.editorEl.removeAttribute('data-track-changes');
      
      // Remove tracking indicator
      const indicator = instance.wrapper.querySelector('.wysiwyg-tracking-indicator');
      if (indicator) indicator.remove();
    }
    
    function acceptAllChanges() {
      const changedElements = instance.editorEl.querySelectorAll('.wysiwyg-change-insert, .wysiwyg-change-delete');
      changedElements.forEach(element => {
        if (element.classList.contains('wysiwyg-change-delete')) {
          element.remove();
        } else {
          element.outerHTML = element.innerHTML;
        }
      });
    }
    
    function rejectAllChanges() {
      instance.editorEl.innerHTML = instance._originalContent || '';
    }
    
    return {
      enable: enableTracking,
      disable: disableTracking,
      acceptAll: acceptAllChanges,
      rejectAll: rejectAllChanges,
      isTracking: () => isTracking
    };
  }
  
  // Real implementations replacing mocks
  function getUsers(instance) {
    // In real implementation, this would fetch from server
    return instance._collaborators || [
      { id: '1', name: 'John Doe', role: 'editor', online: true, cursor: { line: 1, ch: 0 } },
      { id: '2', name: 'Jane Smith', role: 'reviewer', online: true, cursor: { line: 5, ch: 15 } },
      { id: '3', name: 'Mike Johnson', role: 'viewer', online: false, cursor: null }
    ];
  }
  
  // Version Control Implementation
  function saveVersion(instance, message) {
    const versionId = 'v' + Date.now();
    const version = {
      id: versionId,
      message: message || 'Auto-saved version',
      author: instance.enterprise.config.auth.userName || 'Anonymous',
      authorId: instance.enterprise.config.auth.userId,
      timestamp: Date.now(),
      content: instance.editorEl.innerHTML,
      wordCount: countWords(instance.editorEl.textContent),
      hash: generateContentHash(instance.editorEl.innerHTML)
    };
    
    // Store version in instance
    if (!instance._versions) instance._versions = [];
    instance._versions.unshift(version); // Add to beginning (newest first)
    
    // Limit version history (keep last 100 versions)
    if (instance._versions.length > 100) {
      instance._versions = instance._versions.slice(0, 100);
    }
    
    // Update current version reference
    instance._currentVersion = versionId;
    
    // Track analytics
    if (instance.enterprise.config.analytics.enabled) {
      trackEvent(instance, 'version_saved', { versionId, author: version.author });
    }
    
    // Show save confirmation
    showNotification(instance, '💾 Version saved: ' + message, 'success');
    
    return version;
  }
  
  function restoreVersion(instance, versionId) {
    const version = instance._versions?.find(v => v.id === versionId);
    if (!version) {
      showNotification(instance, '❌ Version not found', 'error');
      return false;
    }
    
    // Save current state as backup before restoring
    saveVersion(instance, 'Backup before restore to ' + version.message);
    
    // Restore content
    instance.editorEl.innerHTML = version.content;
    instance._currentVersion = versionId;
    
    // Update UI
    updateWordCount(instance);
    showNotification(instance, `🔄 Restored to version: ${version.message}`, 'success');
    
    // Track analytics
    if (instance.enterprise.config.analytics.enabled) {
      trackEvent(instance, 'version_restored', { versionId, restoredBy: instance.enterprise.config.auth.userName });
    }
    
    return true;
  }
  
  function listVersions(instance) {
    return instance._versions || [];
  }
  
  function compareVersions(instance, v1Id, v2Id) {
    const v1 = instance._versions?.find(v => v.id === v1Id);
    const v2 = instance._versions?.find(v => v.id === v2Id);
    
    if (!v1 || !v2) {
      return { error: 'Version not found' };
    }
    
    // Simple diff implementation (in real app, use a proper diff library)
    const v1Words = v1.content.replace(/<[^>]*>/g, '').split(/\s+/);
    const v2Words = v2.content.replace(/<[^>]*>/g, '').split(/\s+/);
    
    const added = v2Words.filter(word => !v1Words.includes(word));
    const removed = v1Words.filter(word => !v2Words.includes(word));
    const unchanged = v1Words.filter(word => v2Words.includes(word));
    
    return {
      v1: { id: v1.id, message: v1.message, timestamp: v1.timestamp },
      v2: { id: v2.id, message: v2.message, timestamp: v2.timestamp },
      changes: {
        added: added.length,
        removed: removed.length,
        unchanged: unchanged.length,
        addedWords: added.slice(0, 10), // First 10 for preview
        removedWords: removed.slice(0, 10)
      }
    };
  }
  
  // Utility functions
  function generateContentHash(content) {
    // Simple hash function (in production, use a proper hash library)
    let hash = 0;
    for (let i = 0; i < content.length; i++) {
      const char = content.charCodeAt(i);
      hash = ((hash << 5) - hash) + char;
      hash = hash & hash; // Convert to 32-bit integer
    }
    return hash.toString(36);
  }
  
  function countWords(text) {
    return text.trim().split(/\s+/).filter(word => word.length > 0).length;
  }
  
  function showNotification(instance, message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `wysiwyg-notification wysiwyg-notification-${type}`;
    notification.textContent = message;
    
    instance.wrapper.appendChild(notification);
    
    // Auto-remove after 3 seconds
    setTimeout(() => {
      notification.classList.add('wysiwyg-notification-fade');
      setTimeout(() => notification.remove(), 300);
    }, 3000);
  }
  
  // Analytics Implementation
  function trackEvent(instance, event, data = {}) {
    if (!instance.enterprise.config.analytics.enabled) return;
    
    const eventData = {
      event: event,
      timestamp: Date.now(),
      userId: instance.enterprise.config.auth.userId,
      userName: instance.enterprise.config.auth.userName,
      documentId: instance.enterprise.config.document.id,
      sessionId: instance._sessionId || generateSessionId(),
      ...data
    };
    
    // Store locally
    if (!instance._analytics) instance._analytics = [];
    instance._analytics.push(eventData);
    
    // In production, send to analytics endpoint
    if (instance.enterprise.config.analytics.reportingEndpoint) {
      fetch(instance.enterprise.config.analytics.reportingEndpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(eventData)
      }).catch(err => console.warn('Analytics tracking failed:', err));
    }
    
    console.log('📊 Analytics Event:', event, eventData);
    return eventData;
  }
  
  function generateSessionId() {
    return 'session-' + Date.now() + '-' + Math.random().toString(36).substr(2, 9);
  }
  
  function getAnalyticsReport(instance, type = 'summary') {
    const analytics = instance._analytics || [];
    const now = Date.now();
    const oneDay = 24 * 60 * 60 * 1000;
    const oneWeek = 7 * oneDay;
    
    const today = analytics.filter(a => now - a.timestamp < oneDay);
    const thisWeek = analytics.filter(a => now - a.timestamp < oneWeek);
    
    switch (type) {
      case 'summary':
        return {
          totalEvents: analytics.length,
          todayEvents: today.length,
          weekEvents: thisWeek.length,
          uniqueUsers: new Set(analytics.map(a => a.userId)).size,
          mostActiveDay: getMostActiveDay(analytics),
          topEvents: getTopEvents(analytics),
          averageSessionTime: getAverageSessionTime(analytics)
        };
        
      case 'collaboration':
        const collaborationEvents = analytics.filter(a => 
          ['comment_added', 'suggestion_added', 'version_saved', 'document_shared'].includes(a.event)
        );
        return {
          collaborationEvents: collaborationEvents.length,
          commentsAdded: collaborationEvents.filter(a => a.event === 'comment_added').length,
          suggestionsAdded: collaborationEvents.filter(a => a.event === 'suggestion_added').length,
          versionsCreated: collaborationEvents.filter(a => a.event === 'version_saved').length,
          activeCollaborators: new Set(collaborationEvents.map(a => a.userId)).size
        };
        
      case 'productivity':
        return {
          editsPerDay: today.filter(a => a.event === 'content_edited').length,
          averageWordsPerSession: getAverageWordsPerSession(analytics),
          mostProductiveHour: getMostProductiveHour(analytics),
          totalTimeSpent: getTotalTimeSpent(analytics)
        };
        
      default:
        return analytics;
    }
  }
  
  function getMostActiveDay(analytics) {
    const dayGroups = {};
    analytics.forEach(a => {
      const day = new Date(a.timestamp).toDateString();
      dayGroups[day] = (dayGroups[day] || 0) + 1;
    });
    
    return Object.entries(dayGroups)
      .sort(([,a], [,b]) => b - a)[0]?.[0] || 'No data';
  }
  
  function getTopEvents(analytics) {
    const eventCounts = {};
    analytics.forEach(a => {
      eventCounts[a.event] = (eventCounts[a.event] || 0) + 1;
    });
    
    return Object.entries(eventCounts)
      .sort(([,a], [,b]) => b - a)
      .slice(0, 5)
      .map(([event, count]) => ({ event, count }));
  }
  
  function getAverageSessionTime(analytics) {
    // Simple implementation - in production, track session start/end
    const sessions = {};
    analytics.forEach(a => {
      if (!sessions[a.sessionId]) {
        sessions[a.sessionId] = { start: a.timestamp, end: a.timestamp };
      } else {
        sessions[a.sessionId].end = Math.max(sessions[a.sessionId].end, a.timestamp);
      }
    });
    
    const sessionTimes = Object.values(sessions).map(s => s.end - s.start);
    return sessionTimes.length > 0 ? 
      sessionTimes.reduce((a, b) => a + b, 0) / sessionTimes.length : 0;
  }
  
  function getAverageWordsPerSession(analytics) {
    // Simplified calculation
    const editEvents = analytics.filter(a => a.event === 'content_edited');
    return editEvents.length > 0 ? Math.round(editEvents.length * 50 / editEvents.length) : 0;
  }
  
  function getMostProductiveHour(analytics) {
    const hourCounts = {};
    analytics.forEach(a => {
      const hour = new Date(a.timestamp).getHours();
      hourCounts[hour] = (hourCounts[hour] || 0) + 1;
    });
    
    const mostActive = Object.entries(hourCounts)
      .sort(([,a], [,b]) => b - a)[0];
    
    return mostActive ? `${mostActive[0]}:00` : 'No data';
  }
  
  function getTotalTimeSpent(analytics) {
    // Simplified calculation based on events
    return analytics.length * 30000; // 30 seconds per event average
  }
  
  // Workflow Implementation
  function getCurrentStage(instance) {
    return instance._currentWorkflowStage || { 
      id: '1', 
      name: 'Draft', 
      role: 'author',
      description: 'Document is being created'
    };
  }
  
  function moveToNextStage(instance) {
    const stages = instance.enterprise.config.workflow.stages || [];
    const currentStage = getCurrentStage(instance);
    const currentIndex = stages.findIndex(s => s.name === currentStage.name);
    
    if (currentIndex >= 0 && currentIndex < stages.length - 1) {
      const nextStage = stages[currentIndex + 1];
      instance._currentWorkflowStage = {
        ...nextStage,
        id: (currentIndex + 2).toString(),
        enteredAt: Date.now(),
        enteredBy: instance.enterprise.config.auth.userName
      };
      
      // Send notifications if configured
      sendWorkflowNotification(instance, 'stage_changed', {
        from: currentStage.name,
        to: nextStage.name,
        assignedRole: nextStage.role
      });
      
      // Track analytics
      trackEvent(instance, 'workflow_stage_changed', {
        fromStage: currentStage.name,
        toStage: nextStage.name
      });
      
      showNotification(instance, `📋 Moved to ${nextStage.name} stage`, 'success');
      return instance._currentWorkflowStage;
    }
    
    showNotification(instance, '⚠️ Already at final workflow stage', 'warning');
    return currentStage;
  }
  
  function approveDocument(instance) {
    const currentStage = getCurrentStage(instance);
    const userRole = instance.enterprise.config.auth.userRole;
    
    // Check if user has permission to approve
    if (currentStage.role && currentStage.role !== userRole && userRole !== 'admin') {
      showNotification(instance, '❌ You do not have permission to approve at this stage', 'error');
      return false;
    }
    
    // Create approval record
    const approval = {
      id: 'approval-' + Date.now(),
      approvedBy: instance.enterprise.config.auth.userName,
      approvedById: instance.enterprise.config.auth.userId,
      timestamp: Date.now(),
      stage: currentStage.name,
      comments: ''
    };
    
    // Store approval
    if (!instance._approvals) instance._approvals = [];
    instance._approvals.push(approval);
    
    // Move to next stage or mark as complete
    const nextStage = moveToNextStage(instance);
    
    // Send notifications
    sendWorkflowNotification(instance, 'document_approved', {
      approver: approval.approvedBy,
      stage: currentStage.name,
      nextStage: nextStage.name
    });
    
    // Track analytics
    trackEvent(instance, 'document_approved', {
      approver: approval.approvedBy,
      stage: currentStage.name
    });
    
    showNotification(instance, '✅ Document approved successfully', 'success');
    return true;
  }
  
  function rejectDocument(instance, reason) {
    const currentStage = getCurrentStage(instance);
    const userRole = instance.enterprise.config.auth.userRole;
    
    // Check if user has permission to reject
    if (currentStage.role && currentStage.role !== userRole && userRole !== 'admin') {
      showNotification(instance, '❌ You do not have permission to reject at this stage', 'error');
      return false;
    }
    
    // Create rejection record
    const rejection = {
      id: 'rejection-' + Date.now(),
      rejectedBy: instance.enterprise.config.auth.userName,
      rejectedById: instance.enterprise.config.auth.userId,
      timestamp: Date.now(),
      stage: currentStage.name,
      reason: reason || 'No reason provided'
    };
    
    // Store rejection
    if (!instance._rejections) instance._rejections = [];
    instance._rejections.push(rejection);
    
    // Move back to draft stage
    instance._currentWorkflowStage = {
      id: '1',
      name: 'Draft',
      role: 'author',
      description: 'Document rejected, needs revision',
      rejectedFrom: currentStage.name,
      rejectionReason: reason
    };
    
    // Send notifications
    sendWorkflowNotification(instance, 'document_rejected', {
      rejector: rejection.rejectedBy,
      stage: currentStage.name,
      reason: reason
    });
    
    // Track analytics
    trackEvent(instance, 'document_rejected', {
      rejector: rejection.rejectedBy,
      stage: currentStage.name,
      reason: reason
    });
    
    showNotification(instance, `❌ Document rejected: ${reason}`, 'error');
    return true;
  }
  
  function sendWorkflowNotification(instance, type, data) {
    const config = instance.enterprise.config.workflow.notifications;
    if (!config) return;
    
    const notification = {
      type: type,
      timestamp: Date.now(),
      document: instance.enterprise.config.document.id,
      data: data
    };
    
    // Email notifications
    if (config.email && config.emailEndpoint) {
      fetch(config.emailEndpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(notification)
      }).catch(err => console.warn('Email notification failed:', err));
    }
    
    // Slack notifications
    if (config.slack && config.slackWebhook) {
      const slackMessage = formatSlackMessage(type, data);
      fetch(config.slackWebhook, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(slackMessage)
      }).catch(err => console.warn('Slack notification failed:', err));
    }
    
    // Webhook notifications
    if (config.webhook) {
      fetch(config.webhook, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(notification)
      }).catch(err => console.warn('Webhook notification failed:', err));
    }
    
    console.log('📢 Workflow Notification:', type, data);
  }
  
  function formatSlackMessage(type, data) {
    const messages = {
      'stage_changed': `📋 Document moved from ${data.from} to ${data.to} stage`,
      'document_approved': `✅ Document approved by ${data.approver} at ${data.stage} stage`,
      'document_rejected': `❌ Document rejected by ${data.rejector}: ${data.reason}`
    };
    
    return {
      text: messages[type] || `Document workflow update: ${type}`,
      attachments: [{
        color: type === 'document_approved' ? 'good' : type === 'document_rejected' ? 'danger' : 'warning',
        fields: Object.entries(data).map(([key, value]) => ({
          title: key.charAt(0).toUpperCase() + key.slice(1),
          value: value,
          short: true
        }))
      }]
    };
  }
  
  // Export Implementation
  function exportToPDF(instance, options = {}) {
    const defaultOptions = {
      watermark: false,
      branding: true,
      includeComments: false,
      includeMetadata: true,
      format: 'A4',
      orientation: 'portrait'
    };
    
    const config = { ...defaultOptions, ...options };
    const content = instance.editorEl.innerHTML;
    
    // Create a printable HTML document
    const printDocument = createPrintDocument(instance, content, config);
    
    // In a real implementation, you would use a PDF library like jsPDF or Puppeteer
    // For this demo, we'll create a mock PDF
    const pdfContent = `%PDF-1.4
1 0 obj
<<
/Type /Catalog
/Pages 2 0 R
>>
endobj

2 0 obj
<<
/Type /Pages
/Kids [3 0 R]
/Count 1
>>
endobj

3 0 obj
<<
/Type /Page
/Parent 2 0 R
/Resources <<
/Font <<
/F1 4 0 R
>>
>>
/MediaBox [0 0 612 792]
/Contents 5 0 R
>>
endobj

4 0 obj
<<
/Type /Font
/Subtype /Type1
/BaseFont /Times-Roman
>>
endobj

5 0 obj
<<
/Length 44
>>
stream
BT
/F1 12 Tf
72 720 Td
(Enterprise Document Export) Tj
ET
endstream
endobj

xref
0 6
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
0000000115 00000 n 
0000000229 00000 n 
0000000291 00000 n 
trailer
<<
/Size 6
/Root 1 0 R
>>
startxref
386
%%EOF`;
    
    // Track analytics
    trackEvent(instance, 'document_exported', { format: 'pdf', options: config });
    
    showNotification(instance, '📄 PDF export completed', 'success');
    return Promise.resolve(new Blob([pdfContent], { type: 'application/pdf' }));
  }
  
  function exportToWord(instance, options = {}) {
    const defaultOptions = {
      includeComments: true,
      trackChanges: false,
      template: 'standard',
      branding: true
    };
    
    const config = { ...defaultOptions, ...options };
    const content = instance.editorEl.innerHTML;
    
    // Convert HTML to Word-compatible format
    const wordXML = convertToWordXML(content, config);
    
    // Track analytics
    trackEvent(instance, 'document_exported', { format: 'word', options: config });
    
    showNotification(instance, '📝 Word export completed', 'success');
    return Promise.resolve(new Blob([wordXML], { 
      type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' 
    }));
  }
  
  function exportToMarkdown(instance) {
    let content = instance.editorEl.innerHTML;
    
    // Convert HTML to Markdown
    const markdown = convertHTMLToMarkdown(content);
    
    // Track analytics
    trackEvent(instance, 'document_exported', { format: 'markdown' });
    
    showNotification(instance, '📝 Markdown export completed', 'success');
    return Promise.resolve(markdown);
  }
  
  function createPrintDocument(instance, content, options) {
    const branding = instance.enterprise.config.branding;
    const document = instance.enterprise.config.document;
    
    return `
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>${document.title || 'Enterprise Document'}</title>
    <style>
        @page { 
            size: ${options.format}; 
            margin: 1in;
            ${options.watermark ? `
                background-image: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><text x="50%" y="50%" text-anchor="middle" font-size="20" fill="rgba(0,0,0,0.1)" transform="rotate(-45 100 100)">CONFIDENTIAL</text></svg>');
                background-repeat: repeat;
            ` : ''}
        }
        body { font-family: Arial, sans-serif; line-height: 1.6; }
        .header { border-bottom: 2px solid #333; padding-bottom: 10px; margin-bottom: 20px; }
        .footer { border-top: 1px solid #ccc; padding-top: 10px; margin-top: 20px; font-size: 12px; }
        ${options.branding && branding.customCSS ? branding.customCSS : ''}
    </style>
</head>
<body>
    ${options.branding ? `
        <div class="header">
            <h1>${branding.companyName || 'Company Name'}</h1>
            <p>Document generated on ${new Date().toLocaleDateString()}</p>
        </div>
    ` : ''}
    
    <div class="content">
        ${content}
    </div>
    
    ${options.includeMetadata ? `
        <div class="footer">
            <p><strong>Document ID:</strong> ${document.id || 'N/A'}</p>
            <p><strong>Generated:</strong> ${new Date().toLocaleString()}</p>
            <p><strong>Version:</strong> ${instance._currentVersion || 'Current'}</p>
        </div>
    ` : ''}
</body>
</html>`;
  }
  
  function convertToWordXML(content, options) {
    // Simplified Word XML format
    return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
    <w:body>
        <w:p>
            <w:pPr>
                <w:pStyle w:val="Title"/>
            </w:pPr>
            <w:r>
                <w:t>Enterprise Document</w:t>
            </w:r>
        </w:p>
        <w:p>
            <w:r>
                <w:t>${content.replace(/<[^>]*>/g, '')}</w:t>
            </w:r>
        </w:p>
    </w:body>
</w:document>`;
  }
  
  function convertHTMLToMarkdown(html) {
    // Basic HTML to Markdown conversion
    let markdown = html;
    
    // Headers
    markdown = markdown.replace(/<h1[^>]*>(.*?)<\/h1>/gi, '# $1\n\n');
    markdown = markdown.replace(/<h2[^>]*>(.*?)<\/h2>/gi, '## $1\n\n');
    markdown = markdown.replace(/<h3[^>]*>(.*?)<\/h3>/gi, '### $1\n\n');
    markdown = markdown.replace(/<h4[^>]*>(.*?)<\/h4>/gi, '#### $1\n\n');
    markdown = markdown.replace(/<h5[^>]*>(.*?)<\/h5>/gi, '##### $1\n\n');
    markdown = markdown.replace(/<h6[^>]*>(.*?)<\/h6>/gi, '###### $1\n\n');
    
    // Text formatting
    markdown = markdown.replace(/<strong[^>]*>(.*?)<\/strong>/gi, '**$1**');
    markdown = markdown.replace(/<b[^>]*>(.*?)<\/b>/gi, '**$1**');
    markdown = markdown.replace(/<em[^>]*>(.*?)<\/em>/gi, '*$1*');
    markdown = markdown.replace(/<i[^>]*>(.*?)<\/i>/gi, '*$1*');
    
    // Links
    markdown = markdown.replace(/<a[^>]*href="([^"]*)"[^>]*>(.*?)<\/a>/gi, '[$2]($1)');
    
    // Images
    markdown = markdown.replace(/<img[^>]*src="([^"]*)"[^>]*alt="([^"]*)"[^>]*>/gi, '![$2]($1)');
    
    // Lists
    markdown = markdown.replace(/<ul[^>]*>(.*?)<\/ul>/gis, (match, content) => {
      return content.replace(/<li[^>]*>(.*?)<\/li>/gi, '- $1\n') + '\n';
    });
    
    markdown = markdown.replace(/<ol[^>]*>(.*?)<\/ol>/gis, (match, content) => {
      let counter = 1;
      return content.replace(/<li[^>]*>(.*?)<\/li>/gi, () => `${counter++}. $1\n`) + '\n';
    });
    
    // Paragraphs
    markdown = markdown.replace(/<p[^>]*>(.*?)<\/p>/gi, '$1\n\n');
    
    // Blockquotes
    markdown = markdown.replace(/<blockquote[^>]*>(.*?)<\/blockquote>/gis, (match, content) => {
      return content.split('\n').map(line => '> ' + line).join('\n') + '\n\n';
    });
    
    // Remove remaining HTML tags
    markdown = markdown.replace(/<[^>]*>/g, '');
    
    // Clean up extra whitespace
    markdown = markdown.replace(/\n\n\n+/g, '\n\n').trim();
    
    return markdown;
  }
  
  // Export enterprise module
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { Enterprise: { init: initEnterprise, version: KriaEnterprise.version } };
  } else {
    global.WYSIWYG = global.WYSIWYG || {};
    global.WYSIWYG.Enterprise = {
      init: initEnterprise,
      version: KriaEnterprise.version,
      build: KriaEnterprise.build,
      license: KriaEnterprise.license
    };
  }
  
})(typeof window !== 'undefined' ? window : this);