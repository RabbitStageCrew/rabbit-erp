from django.http import HttpResponse


def home(request):
    return HttpResponse("""
    <!DOCTYPE html>
    <html lang="pl">
    <head>
        <title>Rabbit ERP</title>
        <style>
            body{
                background:#1f2937;
                color:white;
                font-family:Arial,sans-serif;
                display:flex;
                justify-content:center;
                align-items:center;
                height:100vh;
                margin:0;
            }
            .card{
                text-align:center;
                padding:50px;
                background:#374151;
                border-radius:20px;
                box-shadow:0 15px 40px rgba(0,0,0,.3);
            }
            h1{
                color:#ff7a00;
                margin-bottom:10px;
            }
            p{
                color:#d1d5db;
            }
            .version{
                margin-top:20px;
                font-size:14px;
                color:#9ca3af;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🐇 Rabbit ERP</h1>
            <h2>Rabbit Stage Crew</h2>
            <p>System działa poprawnie.</p>

            <div class="version">
                Version 0.1.0 DEV
            </div>
        </div>
    </body>
    </html>
    """)
