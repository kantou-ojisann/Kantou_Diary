from django.urls import path
from . import views


app_name = 'diary'
urlpatterns = [
    path('', views.index, name='index'),                                    # 日記アプリのトップページ
    path('page/create/', views.page_create, name='page_create'),            # 日記の新規作成画面
    path('pages/', views.page_list, name='page_list'),                      # 日記の一覧画面
    path('page/<uuid:id>/', views.page_detail, name='page_detail'),         # 日記の詳細画面
    path('page/<uuid:id>/update/', views.page_update, name='page_update'),  # 日記の更新画面
    path('page/<uuid:id>/delete/', views.page_delete, name='page_delete'),  # 日記の削除画面
]