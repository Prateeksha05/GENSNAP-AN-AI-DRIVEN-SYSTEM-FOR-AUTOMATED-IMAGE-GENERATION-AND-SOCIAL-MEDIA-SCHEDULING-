"""
show_database.py
----------------
Run: python show_database.py
Prints all database tables in a clean readable format.
"""

import sqlite3

conn = sqlite3.connect('instagram_app.db')
conn.row_factory = sqlite3.Row
c = conn.cursor()

print("=" * 70)
print("         INSTAGRAM APP DATABASE — instagram_app.db")
print("=" * 70)

# ── USERS TABLE ──────────────────────────────────────────────
print("\n📋 TABLE: users")
print("-" * 70)
c.execute("SELECT id, username, email, created_at FROM users")
users = c.fetchall()
if users:
    print(f"{'ID':<5} {'Username':<20} {'Email':<30} {'Created At'}")
    print("-" * 70)
    for u in users:
        print(f"{u['id']:<5} {u['username']:<20} {u['email']:<30} {u['created_at']}")
else:
    print("  No users found.")

print(f"\n  Total Users: {len(users)}")

# ── SCHEDULED POSTS TABLE ────────────────────────────────────
print("\n\n📋 TABLE: scheduled_posts")
print("-" * 70)
c.execute("SELECT id, user_id, caption, schedule_time, platforms, status, sentiment_label, sentiment_score, created_at FROM scheduled_posts")
posts = c.fetchall()

if posts:
    for p in posts:
        print(f"\n  Post ID       : {p['id']}")
        print(f"  User ID       : {p['user_id']}")
        print(f"  Caption       : {str(p['caption'])[:60]}...")
        print(f"  Schedule Time : {p['schedule_time']}")
        print(f"  Platforms     : {p['platforms']}")
        print(f"  Status        : {p['status']}")
        print(f"  Sentiment     : {p['sentiment_label']} (score: {p['sentiment_score']})")
        print(f"  Created At    : {p['created_at']}")
        print("  " + "-" * 60)
else:
    print("  No posts found.")

# ── SUMMARY ──────────────────────────────────────────────────
c.execute("SELECT COUNT(*) FROM scheduled_posts WHERE status='posted'")
posted = c.fetchone()[0]
c.execute("SELECT COUNT(*) FROM scheduled_posts WHERE status='pending'")
pending = c.fetchone()[0]
c.execute("SELECT COUNT(*) FROM scheduled_posts WHERE sentiment_label='POSITIVE'")
pos = c.fetchone()[0]
c.execute("SELECT COUNT(*) FROM scheduled_posts WHERE sentiment_label='NEGATIVE'")
neg = c.fetchone()[0]
c.execute("SELECT COUNT(*) FROM scheduled_posts WHERE sentiment_label='NEUTRAL'")
neu = c.fetchone()[0]

print("\n" + "=" * 70)
print("  DATABASE SUMMARY")
print("=" * 70)
print(f"  Total Users         : {len(users)}")
print(f"  Total Posts         : {len(posts)}")
print(f"  Published Posts     : {posted}")
print(f"  Scheduled (Pending) : {pending}")
print(f"  Positive Captions   : {pos}")
print(f"  Neutral Captions    : {neu}")
print(f"  Negative Captions   : {neg}")
print("=" * 70)

conn.close()
