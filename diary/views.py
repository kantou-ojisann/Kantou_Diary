from django.shortcuts import render, redirect, get_object_or_404
from django.views     import View
from .forms           import PageForm  # 追加
from .models          import Page      # 追加
from datetime         import datetime
from zoneinfo         import ZoneInfo


# Create your views here.
class IndexView(View):
    def get(self, request):
        datetime_now = datetime.now(
            ZoneInfo('Asia/Tokyo')
        ).strftime('%Y年%m月%d日 %H:%M:%S')
        page_list = Page.objects.order_by('-page_date')[:5]  # 最新5件を取得
        return render(request, 'diary/index.html', {'datetime_now': datetime_now, 'page_list': page_list})
    

class PageCreateView(View):
    # 日記の新規作成画面を表示する
    def get(self, request):
        form = PageForm()
        return render(request, 'diary/page_form.html', {'form': form})
    
    # 日記の新規作成画面からデータを受け取る(保存ボタン押下時に呼び出される)
    def post(self, request):
        form = PageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('diary:index')
        return render(request, 'diary/page_form.html', {'form': form})


class PageListView(View):
    # 日記の一覧画面を表示する
    def get(self, request):
        page_list = Page.objects.order_by('-page_date')
        return render(request, 'diary/page_list.html', {'page_list': page_list})


class PageDetailView(View):
    # 日記の詳細画面を表示する
    def get(self, request, id):
        # idに該当する日記データを取得
        page = get_object_or_404(Page, id=id)
        return render(request, 'diary/page_detail.html', {'page': page})


class PageUpdateView(View):
    def get(self, request, id):
        # idに該当する日記データを取得
        page = get_object_or_404(Page, id=id)
        form = PageForm(instance=page) # フォームに日記データをセット
        return render(request, 'diary/page_update.html', {'form': form})

    def post(self, request, id):
        # idに該当する日記データを取得
        page = get_object_or_404(Page, id=id)
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            return redirect('diary:page_detail', id=id)
        return render(request, 'diary/page_update.html', {'form': form})


class PageDeleteView(View):
    def get(self, request, id):
        page = get_object_or_404(Page, id=id)
        return render(request, 'diary/page_confirm_delete.html', {'page': page})

    # 日記の削除画面からデータを受け取る(削除ボタン押下時に呼び出される)
    def post(self, request, id):
        page = get_object_or_404(Page, id=id)
        if request.method == 'POST':
            page.delete()
            return redirect('diary:page_list')
        return render(request, 'diary/page_confirm_delete.html', {'page': page})


index       = IndexView.as_view()
page_create = PageCreateView.as_view()
page_list   = PageListView.as_view()
page_detail = PageDetailView.as_view()
page_update = PageUpdateView.as_view()
page_delete = PageDeleteView.as_view()
