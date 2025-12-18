from flask import Flask, request
from flask_restful import Api, Resource, reqparse, abort, fields, marshal_with
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
api = Api(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db' 
db = SQLAlchemy(app)

class VideoModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    views = db.Column(db.Integer, nullable=False)
    likes = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"Video(name = {self.name}, views = {self.views}, likes = {self.likes})"
    
with app.app_context():
    db.create_all()

video_put_args = reqparse.RequestParser()
video_put_args.add_argument("name", type=str, help="Name of the video is required", required=True)
video_put_args.add_argument("likes", type=int, help="Likes on the video is required", required=True)
video_put_args.add_argument("views", type=int, help="Views of the video is required", required=True)

video_update_args = reqparse.RequestParser()
video_update_args.add_argument("name", type=str, help="Name of the video is required")
video_update_args.add_argument("likes", type=int, help="Likes on the video is required")
video_update_args.add_argument("views", type=int, help="Views of the video is required")

resource_fields = {
    'id': fields.Integer,
    'name': fields.String,
    'views': fields.Integer,
    'likes': fields.Integer
}

def abort_if_video_doesnt_exist(video_id):
    if not db.session.get(VideoModel, video_id):
        abort(404, message="Could not find video...")

def abort_if_video_exists(video_id):
    if db.session.get(VideoModel, video_id):
        abort(409, message="Video id taken...")

class Video(Resource):
    @marshal_with(resource_fields)
    def get(self, video_id):
        abort_if_video_doesnt_exist(video_id)
        res = db.session.get(VideoModel, video_id)
        return res, 200
    
    @marshal_with(resource_fields)
    def put(self, video_id):
        args = video_put_args.parse_args()
        abort_if_video_exists(video_id)
        video = VideoModel(id=video_id, name=args['name'], views=args['views'], likes=args['likes'])
        try:
            db.session.add(video)
            db.session.commit()
        except:
            abort(500, message="An error occurred while inserting the video.")
        return video, 201
    
    @marshal_with(resource_fields)
    def patch(self, video_id):
        abort_if_video_doesnt_exist(video_id)
        args = video_update_args.parse_args()
        res = db.session.get(VideoModel, video_id)
        if args['name']:
            res.name = args['name']
        if args['views']:
            res.views = args['views']
        if args['likes']:
            res.likes = args['likes']
        try:
            db.session.commit()
        except:
            abort(500, message="An error occurred while updating the video.")
        return res, 200
    
    def delete(self, video_id):
        abort_if_video_doesnt_exist(video_id)
        res = db.session.get(VideoModel, video_id)
        try:
            db.session.delete(res)
            db.session.commit()
        except:
            abort(500, message="An error occurred while deleting the video.")
        return '', 204

class VideoList(Resource):
    @marshal_with(resource_fields)
    def get(self):
        return db.session.query(VideoModel).all(), 200

api.add_resource(Video, "/video/<int:video_id>")
api.add_resource(VideoList, "/videos")

if __name__ == "__main__":
    app.run(debug=True)