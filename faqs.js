// FAQ database for GitHub Pages
// Generated from faqs.csv - Edit the CSV and run csv_to_js.py to update

const faqs = [
    {
        question: "What are your working hours?",
        answer: "Our working hours are 9 AM to 6 PM, Monday to Friday.",
        keywords: ["friday", "hours", "monday", "what", "working"]
    },
    {
        question: "How can I reset my password?",
        answer: "You can reset your password using the 'Forgot Password' option on the login page.",
        keywords: ["forgot", "how", "login", "option", "page", "password", "reset", "using"]
    },
    {
        question: "What is the refund policy?",
        answer: "Refunds can be requested within 30 days of purchase with a valid receipt.",
        keywords: ["days", "policy", "purchase", "receipt", "refund", "refunds", "requested", "valid", "what", "within"]
    },
    {
        question: "Do you offer customer support?",
        answer: "Yes, customer support is available 24/7 via phone, email, and chat.",
        keywords: ["available", "chat", "customer", "email", "offer", "phone", "support", "via", "yes"]
    }
];

// Function to search FAQs (copy this to your index.html)
function searchFAQs(query) {
    const questionWords = query.toLowerCase().split(/\s+/).filter(word => word.length > 2);
    let bestMatch = null;
    let bestScore = 0;
    
    faqs.forEach(faq => {
        let score = 0;
        
        // Check question text (higher weight)
        const faqQuestionWords = faq.question.toLowerCase().split(/\s+/);
        questionWords.forEach(word => {
            if (faqQuestionWords.some(faqWord => faqWord.includes(word) || word.includes(faqWord))) {
                score += 2;
            }
        });
        
        // Check keywords
        questionWords.forEach(word => {
            if (faq.keywords.some(keyword => keyword.includes(word) || word.includes(keyword))) {
                score += 1;
            }
        });
        
        if (score > bestScore) {
            bestScore = score;
            bestMatch = faq;
        }
    });
    
    return { match: bestMatch, score: bestScore };
}
