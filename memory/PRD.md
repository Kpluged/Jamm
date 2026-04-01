# HOC Capital Club - Product Requirements Document

## Original Problem Statement
Make the HOC Capital Club website fully functional with:
1. Landing page with smooth scrolling and animations
2. Full membership system with user registration/login
3. Payment integration for membership tiers ($5K/$10K/$25K yearly) using Stripe
4. Contact form that stores submissions in database

## User Personas
1. **High-Net-Worth Investors** - Primary target audience seeking elite investment opportunities
2. **Prospective Members** - Users exploring membership options
3. **Admin** - Managing member applications and contacts

## Core Requirements (Static)
- Luxurious dark-themed landing page
- JWT-based authentication system
- Three membership tiers: Founder ($5K), Elite ($10K), Platinum ($25K)
- Stripe payment integration
- Contact form with database storage
- Smooth scroll animations

## Architecture
- **Frontend:** React 19 with custom CSS, React Router
- **Backend:** FastAPI with Python
- **Database:** MongoDB (motor async driver)
- **Auth:** JWT tokens (httpOnly cookies), bcrypt password hashing
- **Payments:** Stripe via emergentintegrations library

## What's Been Implemented (Jan 2026)
- [x] Full landing page with all sections (Hero, Features, Stats, Criteria, Testimonials, Pricing, CTA, Footer)
- [x] Navigation with smooth scrolling
- [x] Authentication system (register, login, logout, token refresh)
- [x] User session management with httpOnly cookies
- [x] Admin seeding on startup
- [x] Brute force protection (5 attempts, 15 min lockout)
- [x] Contact form submission with MongoDB storage
- [x] Three membership tiers configuration
- [x] Stripe checkout integration
- [x] Payment status polling and membership activation
- [x] Responsive design for mobile/tablet

## Prioritized Backlog

### P0 (Critical) - None remaining

### P1 (High Priority)
- Password reset email sending (currently logs to console)
- Admin dashboard for viewing contacts/members

### P2 (Medium Priority)
- Member profile page
- Payment history view
- Email notifications for new signups/payments

### P3 (Nice to Have)
- Social login (Google/LinkedIn)
- Newsletter subscription
- Member directory
- Investment deal showcase

## Next Tasks
1. Implement email sending for password resets
2. Build admin dashboard
3. Add member profile page
