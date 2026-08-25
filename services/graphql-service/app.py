import datetime

import graphene
import jwt
from flask import Flask, jsonify, request

app = Flask(__name__)
JWT_SECRET = "carconnect2024"


class Query(graphene.ObjectType):
    health = graphene.String()

    def resolve_health(root, info):
        return "graphql online"


class Mutation(graphene.ObjectType):
    generate_admin_session = graphene.String(username=graphene.String(default_value="ceo.driver"))

    def resolve_generate_admin_session(root, info, username):
        claims = {
            "sub": username,
            "role": "admin",
            "scope": "v2x:operator",
            "pub_key_url": "http://localhost:8000/api/auth/public-key",
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2),
        }
        return jwt.encode(claims, JWT_SECRET, algorithm="HS256")


schema = graphene.Schema(query=Query, mutation=Mutation)


@app.post("/graphql")
def graphql():
    payload = request.get_json(force=True)
    result = schema.execute(payload.get("query", ""))
    out = {}
    if result.data:
        out["data"] = result.data
    if result.errors:
        out["errors"] = [str(e) for e in result.errors]
    return jsonify(out)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004, debug=True)
