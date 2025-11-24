# Item


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** |  | [readonly] [default to undefined]
**createdAt** | **string** |  | [readonly] [default to undefined]
**updatedAt** | **string** |  | [readonly] [default to undefined]
**name** | **string** |  | [default to undefined]
**description** | **string** |  | [default to undefined]
**price** | **number** | Цена в центах, как требует Stripe | [default to undefined]
**currency** | [**CurrencyEnum**](CurrencyEnum.md) |  | [optional] [default to undefined]

## Example

```typescript
import { Item } from './api';

const instance: Item = {
    id,
    createdAt,
    updatedAt,
    name,
    description,
    price,
    currency,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
