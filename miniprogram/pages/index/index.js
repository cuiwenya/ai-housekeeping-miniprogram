const app = getApp();
Page({
  data: {
    banners: [
      { id: 1, imageUrl: '/images/default_banner.png' }, // 改为本地路径
      { id: 2, imageUrl: '/images/default_banner.png' }  // 改为本地路径
    ],
    categories: [
      { id: 101, name: '日常保洁', icon: '🧹', serviceId: 1001 },
      { id: 102, name: '深度保洁', icon: '✨', serviceId: 2001 },
      { id: 103, name: '家电清洗', icon: '📺', serviceId: 3001 },
      { id: 104, name: '月嫂育儿', icon: '👶', serviceId: 4001 },
      { id: 105, name: '家电维修', icon: '🔧', serviceId: 5001 },
      { id: 106, name: '搬家服务', icon: '🚚', serviceId: 6001 }
    ],
    recommendServices: [
      { id: 1001, name: '日常保洁3小时', price: 129, originalPrice: 199, desc: '全屋表面除尘' },
      { id: 2001, name: '深度保洁4小时', price: 229, originalPrice: 299, desc: '厨房/卫生间专项' },
      { id: 3001, name: '空调挂机清洗', price: 99, originalPrice: 159, desc: '高温蒸汽消毒' }
    ],
    dirtyRate: 0,
    recommendFreq: '',
    monthlyPrice: 0,
    notice: '1. 提前24小时预约 2. 人员持证上岗 3. 不满意重做'
  },
  onLoad() {
    this.getAILoad();
    this.getDynamicPrice();
  },
  getAILoad() {
    const userId = app.globalData.userId;
    if (!userId) return;
    wx.request({
      url: `${app.globalData.serverUrl}/api/ai/space_load`,
      method: 'POST',
      data: { user_id: userId },
      success: (res) => {
        if (res.data.dirty_rate) {
          this.setData({
            dirtyRate: res.data.dirty_rate,
            recommendFreq: res.data.recommended_freq
          });
        }
      },
      fail: () => {
        this.setData({ dirtyRate: 1.2, recommendFreq: '每周一次' });
      }
    });
  },
  getDynamicPrice() {
    const userId = app.globalData.userId;
    wx.request({
      url: `${app.globalData.serverUrl}/api/pricing/monthly_dynamic?user_id=${userId}`,
      success: (res) => {
        if (res.data.final_price) this.setData({ monthlyPrice: res.data.final_price });
      },
      fail: () => {
        this.setData({ monthlyPrice: 399 });
      }
    });
  },
  goServiceDetail(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({ url: `/pages/service_detail/service_detail?id=${id}` });
  },
  goCategory(e) {
    const catId = e.currentTarget.dataset.id;
    // 可跳转分类页，这里简单跳转推荐服务
    wx.navigateTo({ url: `/pages/service_detail/service_detail?id=${catId}` });
  },
  goARMarker() {
    wx.navigateTo({ url: '/pages/ar_marker/ar_marker' });
  },
  goBooking() {
    wx.navigateTo({ url: '/pages/booking/booking' });
  },
  goOrders() {
    wx.switchTab({ url: '/pages/orders/orders' });
  },
  callService() {
    wx.makePhoneCall({ phoneNumber: '400-800-8888' });
  }
});