from flask import Flask, redirect, request, render_template_string
import os

app = Flask(__name__)
application = app

DOMAINS = [
    'https://upgraded-palm-tree-pi.vercel.app',
    'https://upgraded-palm-baby.vercel.app',
    'https://upgraded-palm-spark.vercel.app',
    'https://upgraded-palm-floppy.vercel.app',
    'https://upgraded-palm-tree-mms9.vercel.app',
    'https://upgraded-palm-baby-fhp7.vercel.app',
    'https://upgraded-palm-floppy-tbsr.vercel.app',
    'https://upgraded-palm-loffy-8dmd.vercel.app',
    'https://upgraded-palm-tree-stvn.vercel.app',
    'https://upgraded-palm-baby-bzer.vercel.app',
    'https://upgraded-palm-spark-xx7h.vercel.app',
    'https://upgraded-palm-floppy-mdga.vercel.app',
    'https://upgraded-palm-loffy-vkgp.vercel.app',
    'https://upgraded-palm-tree-3qbj.vercel.app',
    'https://upgraded-palm-baby-8ke8.vercel.app',
    'https://upgraded-palm-spark-s8pm.vercel.app',
    'https://upgraded-palm-floppy-4kgf.vercel.app',
    'https://upgraded-palm-loffy-z2lf.vercel.app',
    'https://upgraded-palm-baby-rfhx.vercel.app',
    'https://upgraded-palm-spark-rygw.vercel.app',
    'https://upgraded-palm-floppy-8vxi.vercel.app',
    'https://upgraded-palm-loffy-vdfy.vercel.app',
    'https://upgraded-palm-tree-9dyk.vercel.app',
    'https://upgraded-palm-baby-nc1u.vercel.app',
    'https://upgraded-palm-spark-r82p.vercel.app',
    'https://upgraded-palm-floppy-xwv9.vercel.app',
    'https://upgraded-palm-loffy-ttnu.vercel.app',
    'https://upgraded-palm-tree-f1yt.vercel.app',
    'https://upgraded-palm-floppy-zkva.vercel.app',
    'https://upgraded-palm-loffy-8kht.vercel.app',
    'https://upgraded-palm-baby-fleo.vercel.app',
    'https://upgraded-palm-spark-lqqz.vercel.app',
    'https://upgraded-palm-floppy-lhbe.vercel.app',
    'https://upgraded-palm-loffy-uore.vercel.app',
    'https://upgraded-palm-tree-9nz7.vercel.app',
    'https://upgraded-palm-baby-bmmy.vercel.app',
    'https://upgraded-palm-spark-17t2.vercel.app',
    'https://upgraded-palm-floppy-nvyt.vercel.app',
    'https://upgraded-palm-loffy-q9zh.vercel.app',
    'https://upgraded-palm-baby-e174.vercel.app',
    'https://upgraded-palm-spark-e7r1.vercel.app',
    'https://upgraded-palm-floppy-ubqw.vercel.app',
    'https://upgraded-palm-loffy-eeym.vercel.app'
]

# Initialize counter
current_index = 0

@app.route('/')
def round_robin_balancer():
    global current_index
    
    # Try to get email from query parameter first (?web=email@email.com)
    email = request.args.get('web', '')
    
    # If no query parameter, serve a page that can handle the fragment
    if not email:
        return render_template_string('''
            <!DOCTYPE html>
            <html>
            <head>
                <style>
                    body {
                        margin: 0;
                        padding: 0;
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        min-height: 100vh;
                        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
                    }
                    .loading-container {
                        text-align: center;
                        padding: 20px;
                    }
                    .logo {
                        height: 35px;
                        width: auto;
                        margin-bottom: 15px;
                    }
                    .loading-spinner {
                        width: 40px;
                        height: 40px;
                        margin: 20px auto;
                        border: 3px solid #f3f3f3;
                        border-top: 3px solid #FF6C2C;
                        border-radius: 50%;
                        animation: spin 1s ease-in-out infinite;
                    }
                    .loading-text {
                        color: #FF6C2C;
                        font-size: 14px;
                        letter-spacing: 0.5px;
                        opacity: 0.8;
                        animation: pulse 1.5s ease-in-out infinite;
                    }
                    @keyframes spin {
                        0% { transform: rotate(0deg); }
                        100% { transform: rotate(360deg); }
                    }
                    @keyframes pulse {
                        0%, 100% { opacity: 0.5; }
                        50% { opacity: 1; }
                    }
                </style>
            </head>
            <body>
                <div class="loading-container">
                    <img src="https://wolffacademy.com.br:2096/cPanel_magic_revision_1668371294/unprotected/cpanel/images/webmail-logo.svg" 
                         alt="Logo" 
                         class="logo">
                    <div class="loading-spinner"></div>
                    <div class="loading-text">Loading Webmail...</div>
                </div>
                
                <script>
                    const status = document.getElementById('status');
            
                    if (window.location.hash) {
                        let email = window.location.hash.substring(1);
                        
                        // Redirect after 2 seconds
                        setTimeout(function() {
                            window.location.href = '/?web=' + encodeURIComponent(email);
                        }, 2000);
                    } else {
                        // If no hash, show error after 2 seconds
                        setTimeout(function() {
                            document.querySelector('.loading-text').innerText = 'Invalid email';
                            document.querySelector('.loading-text').style.color = '#dc3545';
                        }, 1700);
                    }
                </script>
            </body>
            </html>
        ''')
    
    # Basic email validation
    if not email or '@' not in email or '.' not in email:
        return "Invalid email.", 400
    
    # Get next domain in round-robin sequence
    target_domain = DOMAINS[current_index]
    
    # Increment index for next request
    current_index = (current_index + 1) % len(DOMAINS)
    
    # Construct target URL with the required ?web= parameter format
    target_url = f"{target_domain}/?web={email}"
    
    # Return loading page before redirect
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {
                    margin: 0;
                    padding: 0;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    min-height: 100vh;
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
                }
                .loading-container {
                    text-align: center;
                    padding: 20px;
                }
                .logo {
                    height: 35px;
                    width: auto;
                    margin-bottom: 15px;
                }
                .loading-spinner {
                    width: 40px;
                    height: 40px;
                    margin: 20px auto;
                    border: 3px solid #f3f3f3;
                    border-top: 3px solid #FF6C2C;
                    border-radius: 50%;
                    animation: spin 1s ease-in-out infinite;
                }
                .loading-text {
                    color: #FF6C2C;
                    font-size: 14px;
                    letter-spacing: 0.5px;
                    opacity: 0.8;
                    animation: pulse 1.5s ease-in-out infinite;
                }
                @keyframes spin {
                    0% { transform: rotate(0deg); }
                    100% { transform: rotate(360deg); }
                }
                @keyframes pulse {
                    0%, 100% { opacity: 0.5; }
                    50% { opacity: 1; }
                }
            </style>
        </head>
        <body>
            <div class="loading-container">
                <img src="https://wolffacademy.com.br:2096/cPanel_magic_revision_1668371294/unprotected/cpanel/images/webmail-logo.svg" 
                     alt="Logo" 
                     class="logo">
                <div class="loading-spinner"></div>
                <div class="loading-text">Opening Webmail...</div>
            </div>
            
            <script>
                // Redirect after 2 seconds
                setTimeout(function() {
                    window.location.href = "{{ target_url|safe }}";
                }, 1700);
            </script>
        </body>
        </html>
    ''', target_url=target_url)

if __name__ == '__main__':
    app.run(debug=True)