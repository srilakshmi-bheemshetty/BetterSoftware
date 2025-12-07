import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent.parent.parent / "src" / "apps" / "backend"
if str(backend_path) not in sys.path:
    sys.path.insert(0, str(backend_path))

from server import app

from modules.authentication.types import AccessTokenErrorCode
from modules.comment.types import CommentErrorCode
from tests.modules.comment.base_test_comment import BaseTestComment


class TestCommentApi(BaseTestComment):

    # ==================== CREATE COMMENT TESTS ====================

    def test_create_comment_success(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment_data = {"content": self.DEFAULT_COMMENT_CONTENT}

        response = self.make_authenticated_request("POST", account.id, task.id, token, data=comment_data)

        assert response.status_code == 201
        assert response.json is not None
        self.assert_comment_response(
            response.json,
            content=self.DEFAULT_COMMENT_CONTENT,
            task_id=task.id,
            account_id=account.id,
        )

    def test_create_comment_missing_content(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment_data = {}

        response = self.make_authenticated_request("POST", account.id, task.id, token, data=comment_data)

        self.assert_error_response(response, 400, CommentErrorCode.BAD_REQUEST)
        assert "Content is required" in response.json.get("message")

    def test_create_comment_empty_body(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)

        response = self.make_authenticated_request("POST", account.id, task.id, token, data=None)

        self.assert_error_response(response, 400, CommentErrorCode.BAD_REQUEST)
        assert "Request body is required" in response.json.get("message")

    def test_create_comment_no_auth(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment_data = {"content": self.DEFAULT_COMMENT_CONTENT}

        response = self.make_unauthenticated_request("POST", account.id, task.id, data=comment_data)

        self.assert_error_response(response, 401, AccessTokenErrorCode.AUTHORIZATION_HEADER_NOT_FOUND)

    def test_create_comment_invalid_token(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        invalid_token = "invalid_token"
        comment_data = {"content": self.DEFAULT_COMMENT_CONTENT}

        response = self.make_authenticated_request("POST", account.id, task.id, invalid_token, data=comment_data)

        self.assert_error_response(response, 401, AccessTokenErrorCode.ACCESS_TOKEN_INVALID)

    def test_create_comment_with_custom_created_by(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        custom_user_name = "custom_user@example.com"
        comment_data = {"content": self.DEFAULT_COMMENT_CONTENT, "created_by": custom_user_name}

        response = self.make_authenticated_request("POST", account.id, task.id, token, data=comment_data)

        assert response.status_code == 201
        assert response.json.get("created_by") == custom_user_name

    # ==================== GET COMMENT TESTS ====================

    def test_get_all_comments_empty(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)

        response = self.make_authenticated_request("GET", account.id, task.id, token)

        assert response.status_code == 200
        self.assert_pagination_response(response.json, expected_items_count=0, expected_total_count=0)

    def test_get_all_comments_with_comments(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comments = self.create_multiple_test_comments(task_id=task.id, account_id=account.id, count=3)

        response = self.make_authenticated_request("GET", account.id, task.id, token)

        assert response.status_code == 200
        self.assert_pagination_response(response.json, expected_items_count=3, expected_total_count=3)
        assert len(response.json["items"]) == 3

    def test_get_all_comments_pagination(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        self.create_multiple_test_comments(task_id=task.id, account_id=account.id, count=15)

        response = self.make_authenticated_request(
            "GET", account.id, task.id, token, query_params="page=1&size=10"
        )

        assert response.status_code == 200
        self.assert_pagination_response(
            response.json, expected_items_count=10, expected_total_count=15, expected_page=1, expected_size=10
        )

    def test_get_all_comments_second_page(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        self.create_multiple_test_comments(task_id=task.id, account_id=account.id, count=15)

        response = self.make_authenticated_request(
            "GET", account.id, task.id, token, query_params="page=2&size=10"
        )

        assert response.status_code == 200
        self.assert_pagination_response(
            response.json, expected_items_count=5, expected_total_count=15, expected_page=2, expected_size=10
        )

    def test_get_all_comments_invalid_page(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)

        response = self.make_authenticated_request(
            "GET", account.id, task.id, token, query_params="page=0&size=10"
        )

        self.assert_error_response(response, 400, CommentErrorCode.BAD_REQUEST)
        assert "Page must be greater than 0" in response.json.get("message")

    def test_get_all_comments_invalid_size(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)

        response = self.make_authenticated_request(
            "GET", account.id, task.id, token, query_params="page=1&size=0"
        )

        self.assert_error_response(response, 400, CommentErrorCode.BAD_REQUEST)
        assert "Size must be greater than 0" in response.json.get("message")

    def test_get_all_comments_no_auth(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)

        response = self.make_unauthenticated_request("GET", account.id, task.id)

        self.assert_error_response(response, 401, AccessTokenErrorCode.AUTHORIZATION_HEADER_NOT_FOUND)

    def test_get_comment_by_id_success(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)

        response = self.make_authenticated_request("GET", account.id, task.id, token, comment_id=comment.id)

        assert response.status_code == 200
        self.assert_comment_response(response.json, expected_comment=comment)

    def test_get_comment_by_id_not_found(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        invalid_comment_id = "000000000000000000000000"

        response = self.make_authenticated_request(
            "GET", account.id, task.id, token, comment_id=invalid_comment_id
        )

        self.assert_error_response(response, 404, CommentErrorCode.NOT_FOUND)
        assert "Comment with id" in response.json.get("message")

    def test_get_comment_by_id_no_auth(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)

        response = self.make_unauthenticated_request("GET", account.id, task.id, comment_id=comment.id)

        self.assert_error_response(response, 401, AccessTokenErrorCode.AUTHORIZATION_HEADER_NOT_FOUND)

    # ==================== UPDATE COMMENT TESTS ====================

    def test_update_comment_success(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)
        updated_content = "Updated comment content"
        comment_data = {"content": updated_content}

        response = self.make_authenticated_request(
            "PATCH", account.id, task.id, token, comment_id=comment.id, data=comment_data
        )

        assert response.status_code == 200
        self.assert_comment_response(response.json, content=updated_content, task_id=task.id, account_id=account.id)

    def test_update_comment_missing_content(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)
        comment_data = {}

        response = self.make_authenticated_request(
            "PATCH", account.id, task.id, token, comment_id=comment.id, data=comment_data
        )

        self.assert_error_response(response, 400, CommentErrorCode.BAD_REQUEST)
        assert "Content is required" in response.json.get("message")

    def test_update_comment_not_found(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        invalid_comment_id = "000000000000000000000000"
        comment_data = {"content": "Updated content"}

        response = self.make_authenticated_request(
            "PATCH", account.id, task.id, token, comment_id=invalid_comment_id, data=comment_data
        )

        self.assert_error_response(response, 404, CommentErrorCode.NOT_FOUND)

    def test_update_comment_no_auth(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)
        comment_data = {"content": "Updated content"}

        response = self.make_unauthenticated_request(
            "PATCH", account.id, task.id, comment_id=comment.id, data=comment_data
        )

        self.assert_error_response(response, 401, AccessTokenErrorCode.AUTHORIZATION_HEADER_NOT_FOUND)

    def test_update_comment_empty_body(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)

        response = self.make_authenticated_request(
            "PATCH", account.id, task.id, token, comment_id=comment.id, data=None
        )

        self.assert_error_response(response, 400, CommentErrorCode.BAD_REQUEST)
        assert "Request body is required" in response.json.get("message")

    # ==================== DELETE COMMENT TESTS ====================

    def test_delete_comment_success(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)

        response = self.make_authenticated_request(
            "DELETE", account.id, task.id, token, comment_id=comment.id
        )

        assert response.status_code == 204

        # Verify comment is deleted
        try:
            self.create_test_comment(task_id=task.id, account_id=account.id)
            from modules.comment.comment_service import CommentService
            from modules.comment.types import GetCommentParams
            CommentService.get_comment(params=GetCommentParams(task_id=task.id, comment_id=comment.id))
            assert False, "Expected CommentNotFoundError"
        except Exception as e:
            assert "not found" in str(e).lower()

    def test_delete_comment_not_found(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        invalid_comment_id = "000000000000000000000000"

        response = self.make_authenticated_request(
            "DELETE", account.id, task.id, token, comment_id=invalid_comment_id
        )

        self.assert_error_response(response, 404, CommentErrorCode.NOT_FOUND)

    def test_delete_comment_no_auth(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)

        response = self.make_unauthenticated_request("DELETE", account.id, task.id, comment_id=comment.id)

        self.assert_error_response(response, 401, AccessTokenErrorCode.AUTHORIZATION_HEADER_NOT_FOUND)

    def test_delete_comment_already_deleted(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)

        # Delete the comment
        response1 = self.make_authenticated_request(
            "DELETE", account.id, task.id, token, comment_id=comment.id
        )
        assert response1.status_code == 204

        # Try to delete again
        response2 = self.make_authenticated_request(
            "DELETE", account.id, task.id, token, comment_id=comment.id
        )
        self.assert_error_response(response2, 404, CommentErrorCode.NOT_FOUND)

    # ==================== MULTIPLE COMMENTS TESTS ====================

    def test_create_multiple_comments_on_same_task(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)

        for i in range(5):
            comment_data = {"content": f"Comment {i+1}"}
            response = self.make_authenticated_request("POST", account.id, task.id, token, data=comment_data)
            assert response.status_code == 201

        # Verify all comments are created
        response = self.make_authenticated_request("GET", account.id, task.id, token)
        assert response.status_code == 200
        self.assert_pagination_response(response.json, expected_items_count=5, expected_total_count=5)

    def test_comments_ordered_by_created_at_descending(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        self.create_multiple_test_comments(task_id=task.id, account_id=account.id, count=3)

        response = self.make_authenticated_request("GET", account.id, task.id, token)

        assert response.status_code == 200
        items = response.json["items"]
        # Most recent comments should come first
        assert items[0]["content"] == "Comment 3"
        assert items[1]["content"] == "Comment 2"
        assert items[2]["content"] == "Comment 1"

    def test_update_and_get_updated_comment(self) -> None:
        account, token = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)
        updated_content = "This is updated content"

        # Update the comment
        update_data = {"content": updated_content}
        response1 = self.make_authenticated_request(
            "PATCH", account.id, task.id, token, comment_id=comment.id, data=update_data
        )
        assert response1.status_code == 200
        assert response1.json["content"] == updated_content
        assert response1.json["updated_at"] is not None

        # Get the comment and verify the update
        response2 = self.make_authenticated_request("GET", account.id, task.id, token, comment_id=comment.id)
        assert response2.status_code == 200
        assert response2.json["content"] == updated_content
