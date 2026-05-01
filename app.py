from flask import Flask
from prometheus_client import make_wsgi_app, Counter
from werkzeug.middleware.dispatcher import DispatcherMiddleware

app = Flask(__name__)

# 1. Create the Metrics (The wires attached to Prometheus)
VIEW_COUNTER = Counter('connect_job_views_total', 'Total number of job views')
APPLY_COUNTER = Counter('connect_job_applications_total', 'Total number of applications submitted')

# 2. Add metrics to the app route
app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {
    '/metrics': make_wsgi_app()
})

@app.route('/')
def home():
    VIEW_COUNTER.inc() 
    return "Welcome to the Connect Career Portal! Looking for a job?"

@app.route('/apply')
def apply():
    APPLY_COUNTER.inc() 
    return "Application submitted successfully!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
