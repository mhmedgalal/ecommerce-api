from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .filters import ProductFilter
from .models import Product, Review
from .serializers import ProductSerializers, ReviewSerializers
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.db.models import Avg


# جلب كل المنتجات مع الفلترة والصفحات
@api_view(['GET'])
def get_all_product(request):
    filter_set = ProductFilter(request.GET, queryset=Product.objects.all().order_by('id'))
    count = filter_set.qs.count()
    res_page = 2
    paginator = PageNumberPagination()
    paginator.page_size = res_page
    queryset = paginator.paginate_queryset(filter_set.qs, request)

    serializer = ProductSerializers(queryset, many=True)
    return Response({'products': serializer.data, 'per page': res_page, 'count': count})


# جلب منتج عن طريق الـ ID
@api_view(['GET'])
def get_by_id_product(request, pk):
    product_instance = get_object_or_404(Product, id=pk)
    serializer = ProductSerializers(product_instance, many=False)
    return Response({'products': serializer.data})


# إضافة منتج جديد
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def new_product(request):
    data = request.data
    serializer = ProductSerializers(data=data)
    if serializer.is_valid():
        product_instance = Product.objects.create(**data, user=request.user)
        res = ProductSerializers(product_instance, many=False)
        return Response({"product": res.data})
    else:
        return Response(serializer.errors)


# تحديث منتج
@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_product(request, pk):
    prod = get_object_or_404(Product, id=pk)

    if prod.user != request.user:
        return Response({"error": "sorry you can not update this product"}, status=status.HTTP_403_FORBIDDEN)

    prod.name = request.data['name']
    prod.description = request.data['description']
    prod.price = request.data['price']
    prod.brand = request.data['brand']
    prod.category = request.data['category']
    prod.ratings = request.data['ratings']
    prod.stock = request.data['stock']

    prod.save()
    serializer = ProductSerializers(prod, many=False)
    return Response({"product": serializer.data})


# حذف منتج
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_product(request, pk):
    prod = get_object_or_404(Product, id=pk)

    if prod.user != request.user:
        return Response({"error": "sorry you can not update this product"}, status=status.HTTP_403_FORBIDDEN)

    prod.delete()
    return Response({"detail": "delete product is done"})


# إضافة أو تحديث مراجعة
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_review(request, pk):
    user = request.user
    product_instance = get_object_or_404(Product, id=pk)
    data = request.data
    existing_review = product_instance.reviews.filter(user=user)

    # التحقق من صحة التقييم
    if data.get('rating', 0) <= 0 or data['rating'] > 5:
        return Response({"error": "Invalid rating. Please provide a rating between 1 and 5."},
                        status=status.HTTP_400_BAD_REQUEST)

    # تحديث المراجعة لو كانت موجودة
    if existing_review.exists():
        existing_review.update(rating=data['rating'], comment=data['comment'])
    else:
        Review.objects.create(
            user=user,
            product=product_instance,
            rating=data['rating'],
            comment=data['comment']
        )

    # تحديث متوسط التقييمات
    rating_avg = product_instance.reviews.aggregate(avg_rating=Avg('rating'))
    product_instance.ratings = rating_avg['avg_rating'] or 0
    product_instance.save()

    return Response({"success": "Review added/updated successfully"},
                    status=status.HTTP_201_CREATED)

# حذف مراجعة
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_review(request, pk):
    user = request.user
    product_instance = get_object_or_404(Product, id=pk)
    review = product_instance.reviews.filter(user=user).first()

    if review:
        review.delete()
        rating_avg = product_instance.reviews.aggregate(avg_rating=Avg('rating'))
        product_instance.ratings = rating_avg['avg_rating'] or 0
        product_instance.save()
        return Response({"success": "Review deleted successfully."})
    else:
        return Response({"error": "Review not found."}, 
                        status=status.HTTP_404_NOT_FOUND)

