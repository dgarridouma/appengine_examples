# Copyright 2018 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from flask import Flask, render_template, request, Response
from google.cloud import bigquery

bigquery_client = bigquery.Client()
app = Flask(__name__)


def fetch_measurements(limit=None):
    squery = "SELECT * FROM `midataset.mitabla` ORDER BY `when` DESC"

    if not limit is None:
        squery = squery + " LIMIT "+str(limit)

    query = (squery)
    query_job = bigquery_client.query(query,location="EU") # or US     
    return query_job


@app.route('/list_jinja')
def list_jinja():
    measurements=fetch_measurements(limit=100)

    return render_template('db.html', readings = measurements)


@app.route('/list_jquery')
def list_jquery():
    measurements=fetch_measurements(limit=100)

    return render_template('db_jquery.html', readings = measurements)



@app.route('/')
def list():
    measurements=fetch_measurements(limit=100)

    result=""
    for m in measurements:
        result+=str(m['when'])+" "+str(m['temperature'])+" "+str(m['pressure'])+" "+str(m['humidity'])+"\n"

    return Response(str(result), mimetype='text/plain')



if __name__ == '__main__':
    # This is used when running locally only. When deploying to Google App
    # Engine, a webserver process such as Gunicorn will serve the app. This
    # can be configured by adding an `entrypoint` to app.yaml.

    # Flask's development server will automatically serve static files in
    # the "static" directory. See:
    # http://flask.pocoo.org/docs/1.0/quickstart/#static-files. Once deployed,
    # App Engine itself will serve those files as configured in app.yaml.
    app.run(host='127.0.0.1', port=8080, debug=True)
