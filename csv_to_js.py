#!/usr/bin/env python3
"""
CSV to JavaScript FAQ Converter
This script converts your faqs.csv file to JavaScript format for GitHub Pages
"""

import csv
import json
import re

def csv_to_js_faqs(csv_file='faqs.csv', output_file='faqs.js'):
    """Convert CSV file to JavaScript FAQ array"""
    faqs = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                question = row['Question'].strip()
                answer = row['Answer'].strip()
                
                # Generate keywords from question and answer
                keywords = generate_keywords(question + ' ' + answer)
                
                faq_entry = {
                    'question': question,
                    'answer': answer,
                    'keywords': keywords
                }
                faqs.append(faq_entry)
        
        # Generate JavaScript code
        js_code = generate_js_code(faqs)
        
        # Write to file
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write(js_code)
        
        print(f"✅ Converted {len(faqs)} FAQs from {csv_file} to {output_file}")
        print(f"📝 Copy the content of {output_file} and paste it into your index.html file")
        
        return faqs
        
    except FileNotFoundError:
        print(f"❌ Error: {csv_file} not found!")
        return []
    except Exception as e:
        print(f"❌ Error: {e}")
        return []

def generate_keywords(text):
    """Generate keywords from text"""
    # Remove common words and punctuation
    common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'can', 'this', 'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'my', 'your', 'his', 'her', 'its', 'our', 'their'}
    
    # Extract words
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    
    # Filter out common words and duplicates
    keywords = list(set([word for word in words if word not in common_words]))
    
    return sorted(keywords)

def generate_js_code(faqs):
    """Generate JavaScript code for FAQ array"""
    js_code = """// FAQ database for GitHub Pages
// Generated from faqs.csv - Edit the CSV and run csv_to_js.py to update

const faqs = [
"""
    
    for i, faq in enumerate(faqs):
        comma = "," if i < len(faqs) - 1 else ""
        js_code += f"""    {{
        question: {json.dumps(faq['question'])},
        answer: {json.dumps(faq['answer'])},
        keywords: {json.dumps(faq['keywords'])}
    }}{comma}
"""
    
    js_code += """];

// Function to search FAQs (copy this to your index.html)
function searchFAQs(query) {
    const questionWords = query.toLowerCase().split(/\\s+/).filter(word => word.length > 2);
    let bestMatch = null;
    let bestScore = 0;
    
    faqs.forEach(faq => {
        let score = 0;
        
        // Check question text (higher weight)
        const faqQuestionWords = faq.question.toLowerCase().split(/\\s+/);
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
"""
    
    return js_code

def update_html_file(html_file='index.html', js_file='faqs.js'):
    """Update the HTML file with new FAQ data"""
    try:
        with open(js_file, 'r', encoding='utf-8') as file:
            js_content = file.read()
        
        # Extract just the FAQ array
        start_marker = 'const faqs = ['
        end_marker = '];'
        
        start_idx = js_content.find(start_marker)
        end_idx = js_content.find(end_marker, start_idx) + len(end_marker)
        
        if start_idx != -1 and end_idx != -1:
            new_faq_array = js_content[start_idx:end_idx]
            
            print(f"""
📋 To update your index.html file:

1. Open index.html in your editor
2. Find the line that starts with "const faqs = ["
3. Replace the entire FAQ array with this:

{new_faq_array}

Or run: python csv_to_js.py --update-html
            """)
            
        return True
        
    except Exception as e:
        print(f"❌ Error updating HTML: {e}")
        return False

if __name__ == "__main__":
    import sys
    
    print("🔄 CSV to JavaScript FAQ Converter")
    print("=" * 40)
    
    if len(sys.argv) > 1 and sys.argv[1] == '--update-html':
        # Auto-update mode
        faqs = csv_to_js_faqs()
        if faqs:
            update_html_file()
    else:
        # Manual mode
        faqs = csv_to_js_faqs()
        if faqs:
            print("\n📊 FAQ Summary:")
            for i, faq in enumerate(faqs, 1):
                print(f"{i}. {faq['question']}")
            
            print(f"\n🔧 How to update your GitHub Pages:")
            print("1. Edit faqs.csv with your new questions/answers")
            print("2. Run: python csv_to_js.py")
            print("3. Copy the generated code to index.html")
            print("4. Commit and push to GitHub")
            print("5. Your GitHub Pages site will auto-update!")
