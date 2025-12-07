import json
import sys
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

# Add backend to path
backend_path = Path(__file__).parent.parent.parent.parent / "src" / "apps" / "backend"
if str(backend_path) not in sys.path:
    sys.path.insert(0, str(backend_path))

from server import app
from modules.authentication.types import AccessTokenPayload
from modules.comment.types import Comment, CommentErrorCode
from modules.application.common.types import PaginationParams, PaginationResult
from modules.comment.rest_api.comment_rest_api_server import CommentRestApiServer


class TestCommentApiUnit(unittest.TestCase):
    def setUp(self) -> None:
        CommentRestApiServer.create()

    def make_headers(self, token: str):
        return {"Content-Type": "application/json", "Authorization": f"Bearer {token}"}

    @patch("modules.authentication.authentication_service.AuthenticationService.verify_access_token")
    @patch("modules.comment.comment_service.CommentService.create_comment")
    def test_create_comment_success(self, mock_create, mock_verify):
        account_id = "acct1"
        task_id = "task1"
        token = "token1"

        mock_verify.return_value = AccessTokenPayload(account_id=account_id)

        now = datetime.utcnow()
        created_comment = Comment(id="c1", task_id=task_id, account_id=account_id, content="hello", created_by=account_id, created_at=now, updated_at=None)
        mock_create.return_value = created_comment

        with app.test_client() as client:
            resp = client.post(f"/api/accounts/{account_id}/tasks/{task_id}/comments", headers=self.make_headers(token), data=json.dumps({"content": "hello"}))

        self.assertEqual(resp.status_code, 201)
        self.assertIsNotNone(resp.json.get("id"))
        self.assertEqual(resp.json.get("content"), "hello")

    @patch("modules.authentication.authentication_service.AuthenticationService.verify_access_token")
    def test_create_comment_missing_content(self, mock_verify):
        account_id = "acct1"
        task_id = "task1"
        token = "token1"
        mock_verify.return_value = AccessTokenPayload(account_id=account_id)

        with app.test_client() as client:
            resp = client.post(f"/api/accounts/{account_id}/tasks/{task_id}/comments", headers=self.make_headers(token), data=json.dumps({}))

        self.assertEqual(resp.status_code, 400)
        self.assertEqual(resp.json.get("code"), CommentErrorCode.BAD_REQUEST)

    @patch("modules.authentication.authentication_service.AuthenticationService.verify_access_token")
    @patch("modules.comment.comment_service.CommentService.get_paginated_comments")
    def test_get_comments_pagination(self, mock_get_paginated, mock_verify):
        account_id = "acct1"
        task_id = "task1"
        token = "token1"
        mock_verify.return_value = AccessTokenPayload(account_id=account_id)

        now = datetime.utcnow()
        comments = [Comment(id=f"c{i}", task_id=task_id, account_id=account_id, content=f"c{i}", created_by=account_id, created_at=now, updated_at=None) for i in range(3)]
        pagination = PaginationResult(items=comments, pagination_params=PaginationParams(page=1, size=10), total_count=3, total_pages=1)
        mock_get_paginated.return_value = pagination

        with app.test_client() as client:
            resp = client.get(f"/api/accounts/{account_id}/tasks/{task_id}/comments", headers=self.make_headers(token))

        self.assertEqual(resp.status_code, 200)
        self.assertIn("items", resp.json)
        self.assertEqual(len(resp.json["items"]), 3)

    @patch("modules.authentication.authentication_service.AuthenticationService.verify_access_token")
    @patch("modules.comment.comment_service.CommentService.get_comment")
    def test_get_comment_by_id(self, mock_get, mock_verify):
        account_id = "acct1"
        task_id = "task1"
        comment_id = "c1"
        token = "token1"
        mock_verify.return_value = AccessTokenPayload(account_id=account_id)

        now = datetime.utcnow()
        comment = Comment(id=comment_id, task_id=task_id, account_id=account_id, content="hello", created_by=account_id, created_at=now, updated_at=None)
        mock_get.return_value = comment

        with app.test_client() as client:
            resp = client.get(f"/api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id}", headers=self.make_headers(token))

        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json.get("id"), comment_id)

    @patch("modules.authentication.authentication_service.AuthenticationService.verify_access_token")
    @patch("modules.comment.comment_service.CommentService.update_comment")
    def test_update_comment(self, mock_update, mock_verify):
        account_id = "acct1"
        task_id = "task1"
        comment_id = "c1"
        token = "token1"
        mock_verify.return_value = AccessTokenPayload(account_id=account_id)

        now = datetime.utcnow()
        updated = Comment(id=comment_id, task_id=task_id, account_id=account_id, content="updated", created_by=account_id, created_at=now, updated_at=now)
        mock_update.return_value = updated

        with app.test_client() as client:
            resp = client.patch(f"/api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id}", headers=self.make_headers(token), data=json.dumps({"content": "updated"}))

        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json.get("content"), "updated")

    @patch("modules.authentication.authentication_service.AuthenticationService.verify_access_token")
    @patch("modules.comment.comment_service.CommentService.delete_comment")
    def test_delete_comment(self, mock_delete, mock_verify):
        account_id = "acct1"
        task_id = "task1"
        comment_id = "c1"
        token = "token1"
        mock_verify.return_value = AccessTokenPayload(account_id=account_id)

        mock_delete.return_value = None

        with app.test_client() as client:
            resp = client.delete(f"/api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id}", headers=self.make_headers(token))

        self.assertEqual(resp.status_code, 204)


if __name__ == "__main__":
    unittest.main()
