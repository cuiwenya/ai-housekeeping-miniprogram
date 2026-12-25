const app = getApp();
Page({
  data: {
    currentTab: 0,
    orders: [],
    statusMap: ['all', 'pending', 'paid', 'ongoing', 'completed', 'cancelled']
  },
  onShow() {
    this.loadOrders();
  },
  loadOrders() {
    // 从本地存储读取所有订单
    let allOrders = wx.getStorageSync('orders') || [];
    // 过滤掉无效订单（没有 serviceName 的）
    allOrders = allOrders.filter(order => order && order.serviceName);
    // 根据当前 tab 筛选
    const currentStatus = this.data.statusMap[this.data.currentTab];
    let displayOrders = allOrders;
    if (currentStatus !== 'all') {
      displayOrders = allOrders.filter(order => order.status === currentStatus);
    }
    this.setData({ orders: displayOrders });
  },
  onTabChange(e) {
    const idx = e.currentTarget.dataset.index;
    this.setData({ currentTab: idx });
    this.loadOrders();
  },
  cancelOrder(e) {
    const id = e.currentTarget.dataset.id;
    wx.showModal({
      title: '提示',
      content: '确定取消订单？',
      success: (res) => {
        if (res.confirm) {
          let orders = wx.getStorageSync('orders') || [];
          const index = orders.findIndex(o => o.id === id);
          if (index !== -1) {
            orders[index].status = 'cancelled';
            orders[index].statusText = '已取消';
            wx.setStorageSync('orders', orders);
            this.loadOrders();
          }
        }
      }
    });
  },
  viewDetail(e) {
    const order = e.currentTarget.dataset.order;
    wx.showModal({
      title: '订单详情',
      content: `服务：${order.serviceName}\n时间：${order.date} ${order.timeSlot}\n联系人：${order.contactName} ${order.contactPhone}\n金额：¥${order.price}`,
      showCancel: false
    });
  }
});