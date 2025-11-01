from django.shortcuts import render
from django.views.generic import TemplateView,ListView,DetailView,FormView,DeleteView,UpdateView,CreateView
from .models import Post
from django.db.models import Q
from . forms import PostForm
# Create your views here.
class HomeView(ListView):
    model = Post
    template_name = 'core/index.html'
    context_object_name = 'posts'
    paginate_by = 3
    paginate_orphans = 1

    # def get_queryset(self):
    #     query_set =  super().get_queryset()
    #     return query_set.filter(title__contains = 'salom')

    def get_queryset(self):
        search = self.request.GET.get('search')
        if search:
            return super().get_queryset().filter(Q(title__contains = search)|Q(content__contains = search))
        return super().get_queryset()
    

    def get_context_data(self, **kwargs):
        context = super(HomeView,self).get_context_data(**kwargs)
        query = self.request.GET.copy()
        if 'page' in query:
            query.pop('page')
        context["query_param"] = query.urlencode()
        return context
    
class PostDetailView(DetailView):
    model = Post
    template_name = 'core/post_detail.html'

class PostFormView(FormView):
    form_class = PostForm
    template_name = 'core/post-create.html'
    success_url = '/'

    def form_valid(self, form):
        title = form.cleaned_data['title']
        content = form.cleaned_data['content']
        slug = form.cleaned_data['slug']
        Post.objects.create(title=title,content = content,slug = slug   )
        return super().form_valid(form)
class PostCreateView(CreateView):
    model = Post
    fields = ['title','content','slug']
    template_name = 'core/post-create.html'
    success_url = '/'


class PostDeleteView(DeleteView):
       model = Post  
       template_name = 'core/delete.html'
       success_url = '/'  

class PostUpdateView(UpdateView):
    model = Post
    fields = ['title','content','slug']
    template_name = 'core/post-create.html'
    success_url = '/'