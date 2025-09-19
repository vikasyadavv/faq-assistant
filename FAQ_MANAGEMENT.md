# FAQ Management Guide for GitHub Pages

## 📝 How to Add/Update FAQs

### Method 1: Direct HTML Editing (Quick)
1. Open `index.html` in your editor
2. Find the `const faqs = [` section in the JavaScript
3. Add new FAQ objects like this:
```javascript
{
    question: "Your new question?",
    answer: "Your detailed answer here.",
    keywords: ["relevant", "keywords", "for", "search"]
}
```
4. Commit and push to GitHub

### Method 2: CSV + Converter (Recommended)
1. Edit `faqs.csv` and add new rows:
```csv
Question,Answer
"Your new question?","Your detailed answer here."
```
2. Run the converter: `python csv_to_js.py`
3. Copy the generated JavaScript to `index.html`
4. Commit and push to GitHub

## 🔄 Automatic CSV Conversion

The `csv_to_js.py` script automatically:
- ✅ Converts CSV to JavaScript format
- ✅ Generates smart keywords for better search
- ✅ Creates optimized search functions
- ✅ Maintains proper formatting

## 📊 Adding More FAQs - Examples

Add these to your `faqs.csv`:

```csv
Question,Answer
"How do I create an account?","Click the 'Sign Up' button and fill out the registration form."
"What payment methods do you accept?","We accept credit cards, PayPal, Apple Pay, and Google Pay."
"How can I track my order?","Use the tracking number sent to your email or check your account."
"Do you ship internationally?","Yes, we ship worldwide with varying costs and delivery times."
"How do I cancel my subscription?","Go to Account Settings → Subscriptions → Cancel."
"What is your privacy policy?","We protect your data according to GDPR standards. See our Privacy Policy page."
"How do I contact technical support?","Email support@company.com or use the live chat on our website."
"Can I return items?","Yes, returns are accepted within 30 days with original packaging."
"How do I change my email address?","Go to Account Settings → Profile → Update Email Address."
"Do you offer student discounts?","Yes, we offer 20% off for verified students. Contact support for details."
```

## 🎯 Best Practices

### Writing Good FAQ Questions:
- ✅ Use natural language people actually search for
- ✅ Include common variations (e.g., "reset password" and "forgot password")
- ✅ Be specific and actionable

### Writing Good FAQ Answers:
- ✅ Be clear and concise
- ✅ Include specific steps when needed
- ✅ Mention where to find more help

### Keywords Tips:
- ✅ Include synonyms and variations
- ✅ Add action words (reset, create, cancel, track)
- ✅ Include product/service names

## 🚀 Deployment Workflow

1. **Local Testing:**
   ```bash
   # Test your changes locally
   open index.html  # or serve with: python -m http.server 8000
   ```

2. **Update FAQs:**
   ```bash
   # Edit faqs.csv
   vim faqs.csv
   
   # Convert to JavaScript
   python csv_to_js.py
   
   # Copy output to index.html
   ```

3. **Deploy to GitHub:**
   ```bash
   git add .
   git commit -m "Add new FAQs about shipping and returns"
   git push origin main
   ```

4. **Verify Live Site:**
   - Visit: `https://yourusername.github.io/your-repo-name`
   - Test your new questions
   - Verify search functionality

## 📈 Advanced Features

### Custom Categories:
Add category field to organize FAQs:
```javascript
{
    question: "How do I reset my password?",
    answer: "Use the 'Forgot Password' option.",
    keywords: ["password", "reset", "login"],
    category: "account"
}
```

### Priority Scoring:
Add priority to rank important FAQs higher:
```javascript
{
    question: "How do I contact support?",
    answer: "Email us at support@company.com",
    keywords: ["support", "contact", "help"],
    priority: 10  // Higher numbers = higher priority
}
```

## 🔧 Troubleshooting

### FAQ Not Showing Up?
- ✅ Check CSV formatting (proper quotes and commas)
- ✅ Verify JavaScript syntax in index.html
- ✅ Clear browser cache
- ✅ Check browser console for errors

### Search Not Working?
- ✅ Add more keywords to FAQ entries
- ✅ Check for typos in keywords array
- ✅ Test with different search terms

### Changes Not Deploying?
- ✅ Verify files are committed and pushed
- ✅ Check GitHub Actions for deployment status
- ✅ GitHub Pages may take 2-5 minutes to update

## 📱 Mobile Optimization

Your FAQ assistant is already mobile-responsive, but for better mobile experience:
- Keep questions concise (under 60 characters)
- Use bullet points in long answers
- Test on mobile devices before deploying

---

**Your FAQ system is now fully expandable and ready for growth!** 🚀
