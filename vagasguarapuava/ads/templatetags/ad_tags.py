# vagasguarapuava/ads/templatetags/ad_tags.py

from django import template

from vagasguarapuava.ads.models import Ad

register = template.Library()


@register.inclusion_tag("ads/carousel.html")
def ad_carousel():
    ads = [ad for ad in Ad.objects.filter(is_active=True) if ad.is_current()]
    return {"ads": ads}
