import xml.etree.ElementTree as ET
import urllib.request
import re
import html
from flask import Flask, jsonify, render_template

app = Flask(__name__)

FEED_URL = "https://docs.cloud.google.com/feeds/bigquery-release-notes.xml"

def clean_html_text(text):
    """Remove HTML tags and decode HTML entities for social sharing."""
    # Replace common block elements with newlines or spaces to preserve structure
    text = re.sub(r'</?(p|h3|li|div|br)[^>]*>', '\n', text)
    # Remove all other tags
    text = re.sub(r'<[^>]+>', '', text)
    # Decode entities like &amp;, &nbsp;, &lt;, &gt;, etc.
    text = html.unescape(text)
    # Clean up excess whitespace
    text = re.sub(r'\n\s*\n', '\n', text)
    return text.strip()

def fetch_and_parse_feed():
    try:
        # Fetch the feed
        req = urllib.request.Request(
            FEED_URL, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AntigravityFeedReader/1.0'}
        )
        with urllib.request.urlopen(req) as response:
            xml_data = response.read()
        
        # Parse XML
        root = ET.fromstring(xml_data)
        
        # Atom Namespace
        ns = {'atom': 'http://www.w3.org/2005/Atom'}
        
        entries = []
        for entry in root.findall('atom:entry', ns):
            title = entry.find('atom:title', ns)
            title_text = title.text if title is not None else "Unknown Date"
            
            updated = entry.find('atom:updated', ns)
            updated_text = updated.text if updated is not None else ""
            
            link_elem = entry.find('atom:link[@rel="alternate"]', ns)
            link_url = link_elem.attrib.get('href', '') if link_elem is not None else ""
            
            content_elem = entry.find('atom:content', ns)
            content_html = content_elem.text if content_elem is not None else ""
            
            # Parse updates by splitting on <h3> headers.
            updates = []
            if content_html:
                pattern = r'(<h3[^>]*>(.*?)</h3>)'
                matches = list(re.finditer(pattern, content_html, re.DOTALL))
                
                if matches:
                    for i in range(len(matches)):
                        match = matches[i]
                        h3_text = match.group(2).strip()
                        
                        start_pos = match.end()
                        end_pos = matches[i+1].start() if i + 1 < len(matches) else len(content_html)
                        
                        body_html = content_html[start_pos:end_pos].strip()
                        body_plain = clean_html_text(body_html)
                        
                        updates.append({
                            'id': f"{title_text.lower().replace(' ', '_').replace(',', '')}_{i}",
                            'type': h3_text,
                            'content_html': body_html,
                            'content_plain': body_plain
                        })
                else:
                    body_plain = clean_html_text(content_html)
                    updates.append({
                        'id': f"{title_text.lower().replace(' ', '_').replace(',', '')}_0",
                        'type': 'Update',
                        'content_html': content_html,
                        'content_plain': body_plain
                    })
            else:
                updates.append({
                    'id': f"{title_text.lower().replace(' ', '_').replace(',', '')}_0",
                    'type': 'Update',
                    'content_html': '',
                    'content_plain': ''
                })
                
            entries.append({
                'date': title_text,
                'updated': updated_text,
                'link': link_url,
                'updates': updates
            })
            
        return entries, None
    except Exception as e:
        return [], str(e)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/releases')
def releases():
    entries, error = fetch_and_parse_feed()
    if error:
        return jsonify({'status': 'error', 'message': error}), 500
    return jsonify({'status': 'success', 'data': entries})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
