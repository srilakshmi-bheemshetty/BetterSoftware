import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent.parent.parent / "src" / "apps" / "backend"
if str(backend_path) not in sys.path:
    sys.path.insert(0, str(backend_path))

from server import app

from modules.comment.comment_service import CommentService
from modules.comment.types import CreateCommentParams, UpdateCommentParams, DeleteCommentParams, GetCommentParams
from modules.comment.errors import CommentNotFoundError, CommentBadRequestError
from tests.modules.comment.base_test_comment import BaseTestComment


class TestCommentService(BaseTestComment):

    # ==================== CREATE COMMENT SERVICE TESTS ====================

    def test_create_comment_service_success(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        params = CreateCommentParams(
            task_id=task.id,
            account_id=account.id,
            content="Test comment content",
            created_by=account.id,
        )

        comment = CommentService.create_comment(params=params)

        assert comment.id is not None
        assert comment.task_id == task.id
        assert comment.account_id == account.id
        assert comment.content == "Test comment content"
        assert comment.created_by == account.id
        assert comment.created_at is not None

    def test_create_comment_with_empty_content(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        params = CreateCommentParams(
            task_id=task.id,
            account_id=account.id,
            content="",
            created_by=account.id,
        )

        comment = CommentService.create_comment(params=params)

        assert comment.content == ""

    # ==================== GET COMMENT SERVICE TESTS ====================

    def test_get_comment_service_success(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)
        params = GetCommentParams(task_id=task.id, comment_id=comment.id)

        retrieved_comment = CommentService.get_comment(params=params)

        assert retrieved_comment.id == comment.id
        assert retrieved_comment.task_id == task.id
        assert retrieved_comment.content == comment.content

    def test_get_comment_service_not_found(self) -> None:
        task = self.create_test_task(account_id="test_account")
        invalid_comment_id = "000000000000000000000000"
        params = GetCommentParams(task_id=task.id, comment_id=invalid_comment_id)

        try:
            CommentService.get_comment(params=params)
            assert False, "Expected CommentNotFoundError"
        except CommentNotFoundError as e:
            assert "not found" in str(e.message).lower()

    def test_get_paginated_comments_service_success(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        self.create_multiple_test_comments(task_id=task.id, account_id=account.id, count=5)

        from modules.comment.types import GetPaginatedCommentsParams
        from modules.application.common.types import PaginationParams
        params = GetPaginatedCommentsParams(
            task_id=task.id,
            pagination_params=PaginationParams(page=1, size=10, offset=0),
        )

        result = CommentService.get_paginated_comments(params=params)

        assert result.total_count == 5
        assert len(result.items) == 5
        assert result.pagination_params.page == 1

    def test_get_paginated_comments_service_with_pagination(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        self.create_multiple_test_comments(task_id=task.id, account_id=account.id, count=15)

        from modules.comment.types import GetPaginatedCommentsParams
        from modules.application.common.types import PaginationParams
        params = GetPaginatedCommentsParams(
            task_id=task.id,
            pagination_params=PaginationParams(page=2, size=10, offset=0),
        )

        result = CommentService.get_paginated_comments(params=params)

        assert result.total_count == 15
        assert len(result.items) == 5
        assert result.pagination_params.page == 2

    # ==================== UPDATE COMMENT SERVICE TESTS ====================

    def test_update_comment_service_success(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)
        updated_content = "Updated content"
        params = UpdateCommentParams(
            task_id=task.id,
            comment_id=comment.id,
            content=updated_content,
        )

        updated_comment = CommentService.update_comment(params=params)

        assert updated_comment.id == comment.id
        assert updated_comment.content == updated_content
        assert updated_comment.updated_at is not None

    def test_update_comment_service_not_found(self) -> None:
        task = self.create_test_task(account_id="test_account")
        invalid_comment_id = "000000000000000000000000"
        params = UpdateCommentParams(
            task_id=task.id,
            comment_id=invalid_comment_id,
            content="Updated content",
        )

        try:
            CommentService.update_comment(params=params)
            assert False, "Expected CommentNotFoundError"
        except CommentNotFoundError as e:
            assert "not found" in str(e.message).lower()

    # ==================== DELETE COMMENT SERVICE TESTS ====================

    def test_delete_comment_service_success(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)
        params = DeleteCommentParams(task_id=task.id, comment_id=comment.id)

        result = CommentService.delete_comment(params=params)

        assert result.comment_id == comment.id
        assert result.success is True
        assert result.deleted_at is not None

    def test_delete_comment_service_not_found(self) -> None:
        task = self.create_test_task(account_id="test_account")
        invalid_comment_id = "000000000000000000000000"
        params = DeleteCommentParams(task_id=task.id, comment_id=invalid_comment_id)

        try:
            CommentService.delete_comment(params=params)
            assert False, "Expected CommentNotFoundError"
        except CommentNotFoundError as e:
            assert "not found" in str(e.message).lower()

    def test_delete_comment_then_cannot_retrieve(self) -> None:
        account, _ = self.create_account_and_get_token()
        task = self.create_test_task(account_id=account.id)
        comment = self.create_test_comment(task_id=task.id, account_id=account.id)

        # Delete comment
        delete_params = DeleteCommentParams(task_id=task.id, comment_id=comment.id)
        result = CommentService.delete_comment(params=delete_params)
        assert result.success is True

        # Try to retrieve deleted comment
        get_params = GetCommentParams(task_id=task.id, comment_id=comment.id)
        try:
            CommentService.get_comment(params=get_params)
            assert False, "Expected CommentNotFoundError"
        except CommentNotFoundError as e:
            assert "not found" in str(e.message).lower()
